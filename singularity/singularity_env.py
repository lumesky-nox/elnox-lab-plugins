"""Singularity/Apptainer persistent container environment.

Security-hardened with --containall, --no-home, capability dropping. Supports
resource limits and optional persistence via writable overlay dirs that survive sessions
(until the elnox process exits, as when this backend shipped in core).

Imported only by :meth:`SingularityProvider.create_environment`, i.e. on an elnox core that no
longer ships its own Singularity backend.
"""

from __future__ import annotations

import atexit
import hashlib
import logging
import os
import shutil
import stat
import subprocess
import tempfile
import threading
import time
import uuid
from pathlib import Path
from typing import Optional

from agent.secret_scope import get_secret
from elnox_constants import get_elnox_home
from terminal_backends.environment import BaseEnvironment
# The shared spawn helper (stdin written on a thread, stdin errors surfaced by the base class) and
# the shared task-id sanitizer (every backend maps a session id to the same directory name, so
# overlays created while this backend lived in core keep resolving).
from terminal_backends.environment_output import _popen_bash
from terminal_backends.path_utils import sanitize_task_id_for_path

from .provider import apptainer_host_env, find_singularity_executable

logger = logging.getLogger(__name__)


def run_capture(cmd: list[str], *, timeout: float, env: dict | None = None) -> subprocess.CompletedProcess:
    """``subprocess.run`` with text capture and stdin closed, so a CLI that prompts cannot hang the agent."""
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
                          timeout=timeout, check=False, stdin=subprocess.DEVNULL, env=env if env is not None else _apptainer_env())


def bash_argv(cmd_string: str, login: bool = False) -> list[str]:
    return ["bash", "-l", "-c", cmd_string] if login else ["bash", "-c", cmd_string]


def _find_singularity_executable() -> str:
    """Locate the apptainer or singularity CLI binary."""
    exe = find_singularity_executable()
    if exe:
        return exe
    raise RuntimeError(
        "Neither 'apptainer' nor 'singularity' was found in PATH. "
        "Install Apptainer (https://apptainer.org/docs/admin/main/installation.html) "
        "or Singularity and ensure the CLI is available.")


def _ensure_singularity_available() -> str:
    """Preflight check: resolve the executable and verify it responds."""
    exe = _find_singularity_executable()
    try:
        result = run_capture([exe, "version"], timeout=10, env=apptainer_host_env())
    except FileNotFoundError:
        raise RuntimeError(f"Singularity backend selected but '{exe}' could not be executed.")
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"'{exe} version' timed out.")
    if result.returncode != 0:
        stderr = result.stderr.strip()[:200]
        raise RuntimeError(f"'{exe} version' failed (exit code {result.returncode}): {stderr}")
    return exe


def _get_sandbox_dir() -> Path:
    """Host-side root for sandbox storage: ``TERMINAL_SANDBOX_DIR``, else ``{ELNOX_HOME}/sandboxes``."""
    custom = get_secret("TERMINAL_SANDBOX_DIR")
    path = Path(custom) if custom else get_elnox_home() / "sandboxes"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _get_scratch_dir() -> Path:
    """``TERMINAL_SCRATCH_DIR`` override, else a writable ``/scratch`` (HPC), else the sandbox dir."""
    custom_scratch = get_secret("TERMINAL_SCRATCH_DIR")
    if custom_scratch:
        scratch_path = Path(custom_scratch)
    else:
        scratch_path = _get_sandbox_dir() / "singularity"
        scratch = Path("/scratch")
        if scratch.exists() and os.access(scratch, os.W_OK):
            import pwd

            uid = os.getuid()
            try:
                user = pwd.getpwuid(uid).pw_name
            except KeyError:
                user = str(uid)
            scratch_path = scratch / user / "elnox-agent"
            logger.info("Using /scratch for sandboxes: %s", scratch_path)
    return _owned_directory(scratch_path)


def _owned_directory(path: Path, *, private: bool = False) -> Path:
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    info = path.lstat()
    uid = os.geteuid()
    forbidden = 0o077 if private else 0o022
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != uid or info.st_mode & forbidden:
        raise RuntimeError(f"Singularity requires an owner-controlled directory: {path}")
    resolved = path.resolve(strict=True)
    for parent in resolved.parents:
        info = parent.stat()
        if info.st_uid not in (0, uid) or (info.st_mode & 0o022 and not info.st_mode & stat.S_ISVTX):
            raise RuntimeError(f"Singularity cannot use scratch or cache under an untrusted parent: {parent}")
    return resolved


def _profile_key() -> str:
    return hashlib.sha256(os.fsencode(get_elnox_home().resolve())).hexdigest()[:24]


def _get_apptainer_cache_dir() -> Path:
    configured = get_secret("APPTAINER_CACHEDIR") or get_secret("SINGULARITY_CACHEDIR")
    root = Path(configured) if configured else _get_scratch_dir() / ".apptainer"
    root = _owned_directory(root)
    return _owned_directory(root / _profile_key(), private=True)


def _apptainer_env() -> dict[str, str]:
    """Allow only host execution essentials and private Apptainer state."""
    env = apptainer_host_env()
    cache = _get_apptainer_cache_dir()
    config = _owned_directory(cache / "config", private=True)
    for family in ("APPTAINER", "SINGULARITY"):
        env[f"{family}_CACHEDIR"] = str(cache)
        env[f"{family}_CONFIGDIR"] = str(config)
    env.update(DOCKER_CONFIG=str(config), XDG_CONFIG_HOME=str(config), XDG_DATA_HOME=str(config),
               XDG_RUNTIME_DIR=str(config))
    return env


def _registry_credentials(image: str) -> dict[str, str]:
    """Explicit, scoped OCI credentials. Never add them to instance start or exec."""
    first, slash, _ = image.removeprefix("docker://").partition("/")
    registry = first if slash and ("." in first or ":" in first or first == "localhost") else "docker.io"
    configured = get_secret("SINGULARITY_REGISTRY_HOST", "")
    if not configured or registry.lower() != configured.strip().lower():
        return {}
    for family in ("APPTAINER", "SINGULARITY"):
        username = get_secret(f"{family}_DOCKER_USERNAME")
        password = get_secret(f"{family}_DOCKER_PASSWORD")
        if username or password:
            if not username or not password:
                raise RuntimeError(f"Configure both {family}_DOCKER_USERNAME and {family}_DOCKER_PASSWORD")
            return {f"{name}_DOCKER_{key}": value
                    for name in ("APPTAINER", "SINGULARITY")
                    for key, value in (("USERNAME", username), ("PASSWORD", password))}
    raise RuntimeError("The selected Singularity registry requires an explicitly configured credential pair")


_overlay_lock = threading.Lock()
_overlay_roots: dict[tuple[int, str, Path], Path] = {}


def _remove_overlay_root(path: Path, owner_pid: int, identity: tuple[int, int]) -> None:
    if os.getpid() != owner_pid:
        return
    try:
        info = path.lstat()
        if stat.S_ISDIR(info.st_mode) and (info.st_dev, info.st_ino) == identity:
            shutil.rmtree(path)
    except FileNotFoundError:
        pass
    except OSError:
        logger.warning("Could not remove Singularity overlay directory %s", path, exc_info=True)


def _overlay_root() -> Path:
    pid = os.getpid()
    profile = _profile_key()
    scratch = _get_scratch_dir()
    key = (pid, profile, scratch)
    with _overlay_lock:
        root = _overlay_roots.get(key)
        if root is None:
            parent = _owned_directory(scratch / "elnox-overlays")
            root = Path(tempfile.mkdtemp(prefix=f"{profile}-", dir=parent))
            info = root.stat()
            atexit.register(_remove_overlay_root, root, pid, (info.st_dev, info.st_ino))
            _overlay_roots[key] = root
        return root


# The disk warning is advisory and only scans the current process/profile's overlays.
_DISK_USAGE_CACHE_TTL = 300.0
_disk_usage_cache: dict[tuple[int, str], tuple[float, bool]] = {}


def _disk_warning_threshold_gb() -> float:
    raw = get_secret("TERMINAL_DISK_WARNING_GB", "500")
    try:
        return float(raw)
    except ValueError:
        logger.warning("TERMINAL_DISK_WARNING_GB=%r is not a number; using 500", raw)
        return 500.0


def check_disk_usage_warning() -> bool:
    """True when the scratch dirs exceed ``TERMINAL_DISK_WARNING_GB`` (default 500; cached, advisory)."""
    key = os.getpid(), _profile_key()
    timestamp, result = _disk_usage_cache.get(key, (float("-inf"), False))
    if time.monotonic() - timestamp < _DISK_USAGE_CACHE_TTL:
        return result
    try:
        total_bytes = 0
        with _overlay_lock:
            roots = [path for owner, path in _overlay_roots.items() if owner[:2] == key]
        for path in roots:
            for f in path.rglob("*"):
                if f.is_file():
                    try:
                        total_bytes += f.stat().st_size
                    except OSError:
                        logger.debug("Could not stat file %s", f)
        total_gb = total_bytes / (1024 ** 3)
        threshold = _disk_warning_threshold_gb()
        exceeded = total_gb > threshold
        if exceeded:
            logger.warning("Singularity scratch disk usage (%.1fGB) exceeds threshold (%.0fGB).", total_gb, threshold)
        _disk_usage_cache[key] = (time.monotonic(), exceeded)
        return exceeded
    except Exception:
        # Don't update the cache on error so the next call retries.
        logger.debug("Disk usage warning check failed", exc_info=True)
        return False


_sif_build_lock = threading.Lock()


def _get_or_build_sif(image: str, executable: str = "apptainer") -> str:
    """Cache docker:// conversions per profile and publish only complete SIFs."""
    if not image.startswith("docker://"):
        return image
    image_key = hashlib.sha256(image.encode()).hexdigest()
    cache_dir = _get_apptainer_cache_dir()
    sif_path = cache_dir / f"{image_key}.sif"
    if sif_path.is_file():
        return str(sif_path)

    with _sif_build_lock:
        if sif_path.is_file():
            return str(sif_path)

        credentials = _registry_credentials(image)
        env = _apptainer_env()
        env.update(credentials)
        with tempfile.TemporaryDirectory(prefix="build-", dir=cache_dir) as directory:
            stage = Path(directory) / "image.sif"
            env["APPTAINER_TMPDIR"] = env["SINGULARITY_TMPDIR"] = directory
            try:
                result = run_capture([executable, "build", str(stage), image], timeout=600, env=env)
                if result.returncode == 0 and stage.is_file() and stage.stat().st_size:
                    os.replace(stage, sif_path)
                    return str(sif_path)
            except (OSError, subprocess.TimeoutExpired):
                pass
        if credentials:
            raise RuntimeError("Authenticated Singularity image build failed. Check registry access or use a local SIF.")
        logger.warning("Singularity image build failed; retrying the public image reference without credentials")
        return image


class SingularityEnvironment(BaseEnvironment):
    """Hardened Singularity/Apptainer container with resource limits and persistence.

    Spawn-per-call: every execute() spawns a fresh ``apptainer exec ... bash -c`` process.
    Session snapshot preserves env vars across calls; CWD persists via in-band stdout markers.
    """

    # A timed-out `sudo -n true` probe only kills its own exec, never the instance.
    _passwordless_sudo_probe_supported = True

    def __init__(self, image: str, cwd: str = "~", timeout: int = 60, cpu: float = 0,
                 memory: int = 0, disk: int = 0, persistent_filesystem: bool = False,
                 task_id: str = "default"):
        super().__init__(cwd=cwd, timeout=timeout)
        self._env = _apptainer_env()
        self.executable = _ensure_singularity_available()
        self.image = _get_or_build_sif(image, self.executable)
        self.instance_id = f"hermes_{uuid.uuid4().hex[:12]}"
        self._instance_started = False
        self._persistent = persistent_filesystem
        self._task_id = task_id
        self._overlay_dir: Optional[Path] = None
        self._cpu = cpu
        self._memory = memory

        if self._persistent:
            # A raw session-key task_id carries colons etc. unsafe in host path components;
            # the shared sanitizer keeps all backends agreeing on the mapping.
            self._overlay_dir = (
                _overlay_root() / f"overlay-{sanitize_task_id_for_path(task_id)}")
            self._overlay_dir.mkdir(parents=True, exist_ok=True)

        self._start_instance()
        self.init_session()

    def _start_instance(self):
        cmd = [self.executable, "instance", "start", "--containall", "--no-home", "--cleanenv"]
        if self._persistent and self._overlay_dir:
            cmd.extend(["--overlay", str(self._overlay_dir)])
        else:
            cmd.append("--writable-tmpfs")

        try:
            from terminal_backends.credential_files import get_credential_file_mounts, get_skills_directory_mount
            for entry in (*get_credential_file_mounts(), *get_skills_directory_mount()):
                cmd.extend(["--bind", f"{entry['host_path']}:{entry['container_path']}:ro"])
        except Exception as e:
            logger.debug("Singularity: could not load credential/skills mounts: %s", e)

        if self._memory > 0:
            cmd.extend(["--memory", f"{self._memory}M"])
        if self._cpu > 0:
            cmd.extend(["--cpus", str(self._cpu)])
        cmd.extend([str(self.image), self.instance_id])

        try:
            result = run_capture(cmd, timeout=120, env=self._env)
        except subprocess.TimeoutExpired:
            raise RuntimeError("Instance start timed out")
        if result.returncode != 0:
            raise RuntimeError(f"Failed to start instance: {result.stderr}")
        self._instance_started = True
        logger.info("Singularity instance %s started (persistent=%s)", self.instance_id, self._persistent)

    def _run_bash(self, cmd_string: str, *, login: bool = False, timeout: int = 120,
                  stdin_data: str | None = None) -> subprocess.Popen:
        """Spawn a bash process inside the Singularity instance."""
        if not self._instance_started:
            raise RuntimeError("Singularity instance not started")
        cmd = [self.executable, "exec", "--cleanenv", f"instance://{self.instance_id}",
               *bash_argv(cmd_string, login)]
        return _popen_bash(cmd, stdin_data, env=self._env)

    def exec_prefix(self, *, user: Optional[str] = None, interactive: bool = True) -> Optional[list[str]]:
        """Local argv running its remainder inside the instance (stdin always open; runs as the caller,
        so *user* is ignored). Lets Bot Desktop, ``computer_use`` and the browser follow the terminal here."""
        if not self._instance_started:
            return None
        # Shared stream callers have an argv-only API and may inherit ambient environment.
        return ["/usr/bin/env", "-i", *(f"{k}={v}" for k, v in self._env.items()),
                self.executable, "exec", "--cleanenv", f"instance://{self.instance_id}"]

    def cleanup(self):
        """Stop the instance. If persistent, the overlay dir survives (until the process exits)."""
        if self._instance_started:
            try:
                run_capture([self.executable, "instance", "stop", self.instance_id], timeout=30, env=self._env)
                logger.info("Singularity instance %s stopped", self.instance_id)
            except Exception as e:
                logger.warning("Failed to stop Singularity instance %s: %s", self.instance_id, e)
            self._instance_started = False
