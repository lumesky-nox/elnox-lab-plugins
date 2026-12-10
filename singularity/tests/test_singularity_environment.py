"""The container the backend starts: hardening flags, overlay vs tmpfs, limits, mounts, overlay paths,
and the exec prefix Bot Desktop / computer_use / the browser use to follow the terminal inside."""

import os
import stat
import subprocess
from pathlib import Path
from types import SimpleNamespace

import pytest

from singularity_plugin import singularity_env
from terminal_backends.path_utils import sanitize_task_id_for_path


@pytest.fixture(autouse=True)
def _root_owned(monkeypatch):
    """Model a root-owned / for the fake CLI, including in UID-remapped workspaces."""
    real_stat = Path.stat

    def root_owned_stat(path, *args, **kwargs):
        info = real_stat(path, *args, **kwargs)
        if path == Path("/") and info.st_uid != 0:
            fields = list(info)
            fields[stat.ST_UID] = 0
            return os.stat_result(fields)
        return info

    monkeypatch.setattr(Path, "stat", root_owned_stat)


@pytest.fixture
def started(monkeypatch, tmp_path):
    """SingularityEnvironment with the CLI faked: records every argv run_capture gets."""
    calls = []
    monkeypatch.setattr(singularity_env, "_ensure_singularity_available", lambda: "/usr/bin/apptainer")
    monkeypatch.setattr(singularity_env, "_get_or_build_sif",
                        lambda image, executable="apptainer": str(tmp_path / "image.sif"))
    monkeypatch.setattr(singularity_env, "run_capture",
                        lambda cmd, **kw: calls.append(cmd) or SimpleNamespace(returncode=0, stderr=""))
    monkeypatch.setattr(singularity_env.SingularityEnvironment, "init_session", lambda self: None)
    import terminal_backends.credential_files as cf
    monkeypatch.setattr(cf, "get_credential_file_mounts",
                        lambda: [{"host_path": "/h/creds.json", "container_path": "/root/.elnox/creds.json"}])
    monkeypatch.setattr(cf, "get_skills_directory_mount",
                        lambda *a, **k: [{"host_path": "/h/skills", "container_path": "/root/.elnox/skills"}])

    def make(**kwargs):
        env = singularity_env.SingularityEnvironment(image="docker://python:3.12", **kwargs)
        return env, calls
    return make


def test_persistent_instance_is_hardened_limited_and_mounts_read_only(started):
    env, calls = started(cpu=2, memory=4096, persistent_filesystem=True, task_id="default")
    start = calls[0]
    assert start[:6] == ["/usr/bin/apptainer", "instance", "start", "--containall", "--no-home", "--cleanenv"]
    assert start[start.index("--overlay") + 1] == str(env._overlay_dir)
    assert "--writable-tmpfs" not in start
    assert "/h/creds.json:/root/.elnox/creds.json:ro" in start
    assert "/h/skills:/root/.elnox/skills:ro" in start
    assert start[start.index("--memory") + 1] == "4096M"
    assert start[start.index("--cpus") + 1] == "2"
    assert start[-1] == env.instance_id


def test_nonpersistent_instance_uses_tmpfs_and_no_limits_when_zero(started):
    env, calls = started(cpu=0, memory=0, persistent_filesystem=False)
    start = calls[0]
    assert "--writable-tmpfs" in start and "--overlay" not in start
    assert "--memory" not in start and "--cpus" not in start
    assert env._overlay_dir is None


def test_failed_start_raises_with_stderr(monkeypatch, started):
    monkeypatch.setattr(singularity_env, "run_capture",
                        lambda cmd, **kw: SimpleNamespace(returncode=255, stderr="FATAL: no image"))
    with pytest.raises(RuntimeError, match="no image"):
        started()


def test_commands_and_exec_prefix_run_inside_the_instance(monkeypatch, started):
    env, _ = started()
    spawned = []
    monkeypatch.setattr(singularity_env, "_popen_bash", lambda cmd, stdin_data=None, **kw: spawned.append(cmd))
    env._run_bash("echo hi")
    inner = ["/usr/bin/apptainer", "exec", "--cleanenv", f"instance://{env.instance_id}"]
    assert spawned[0] == [*inner, "bash", "-c", "echo hi"]
    prefix = env.exec_prefix(user="root", interactive=False)
    assert prefix[:2] == ["/usr/bin/env", "-i"]
    assert prefix[-4:] == inner


def test_cleanup_stops_the_instance_and_exec_prefix_goes_away(started):
    env, calls = started()
    env.cleanup()
    assert calls[-1] == ["/usr/bin/apptainer", "instance", "stop", env.instance_id]
    assert env.exec_prefix() is None
    with pytest.raises(RuntimeError, match="not started"):
        env._run_bash("true")


def test_scratch_rejects_writable_parent(tmp_path, monkeypatch):
    shared = tmp_path / "shared"
    shared.mkdir()
    shared.chmod(0o777)
    monkeypatch.setenv("TERMINAL_SCRATCH_DIR", str(shared / "scratch"))
    with pytest.raises(RuntimeError, match="untrusted parent"):
        singularity_env._get_scratch_dir()


def test_overlay_dir_sanitizes_colon_in_task_id(started):
    task_id = "session:agent:main:telegram:dm:12345"
    env, _ = started(persistent_filesystem=True, task_id=task_id)
    assert env._overlay_dir.name == f"overlay-{sanitize_task_id_for_path(task_id)}"
    assert ":" not in env._overlay_dir.name
    assert env._overlay_dir.is_dir()


def test_overlay_dir_keeps_safe_task_ids_verbatim(started, tmp_path):
    """A task reuses its overlay within the same profile and process."""
    env, _ = started(persistent_filesystem=True, task_id="default")
    replacement, _ = started(persistent_filesystem=True, task_id="default")
    assert env._overlay_dir == replacement._overlay_dir
    assert env._overlay_dir.name == "overlay-default"
    assert env._overlay_dir.parent.parent == tmp_path / "scratch" / "elnox-overlays"


def test_distinct_session_keys_get_distinct_overlay_dirs(started):
    names = {started(persistent_filesystem=True, task_id=t)[0]._overlay_dir.name
             for t in ("session:agent:main:telegram:dm:111", "session_agent_main_telegram_dm_111")}
    assert len(names) == 2, f"overlay dirs collided: {names}"


def test_sif_is_built_once_from_a_docker_url_and_reused(monkeypatch):
    builds = []

    def fake_run(cmd, **kw):
        builds.append(cmd)
        Path(cmd[2]).write_bytes(b"complete")
        return SimpleNamespace(returncode=0, stderr="")
    monkeypatch.setattr(singularity_env, "run_capture", fake_run)
    first = singularity_env._get_or_build_sif("docker://python:3.12", "apptainer")
    second = singularity_env._get_or_build_sif("docker://python:3.12", "apptainer")
    assert first == second
    assert Path(first).parent == singularity_env._get_apptainer_cache_dir()
    assert Path(first).read_bytes() == b"complete"
    assert len(builds) == 1 and builds[0][:2] == ["apptainer", "build"]


def test_failed_sif_build_falls_back_to_the_docker_url(monkeypatch):
    monkeypatch.setattr(singularity_env, "run_capture",
                        lambda cmd, **kw: SimpleNamespace(returncode=1, stderr="denied"))
    assert singularity_env._get_or_build_sif("docker://python:3.12") == "docker://python:3.12"


def test_failed_sif_build_leaves_no_partial_file_behind(monkeypatch):
    """A truncated SIF used to be cached forever: exists() read as "already built"."""
    cache = singularity_env._get_apptainer_cache_dir()

    def failing_build(cmd, **kw):
        open(cmd[2], "w").close()  # apptainer wrote a partial file, then failed
        return SimpleNamespace(returncode=1, stderr="denied")

    monkeypatch.setattr(singularity_env, "run_capture", failing_build)
    assert singularity_env._get_or_build_sif("docker://python:3.12") == "docker://python:3.12"
    assert not list(cache.glob("*.sif")), "a failed build must not leave a cache hit behind"

    rebuilt = []

    def succeeding_build(cmd, **kw):
        rebuilt.append(cmd)
        Path(cmd[2]).write_bytes(b"complete")
        return SimpleNamespace(returncode=0, stderr="")

    monkeypatch.setattr(singularity_env, "run_capture", succeeding_build)
    assert Path(singularity_env._get_or_build_sif("docker://python:3.12")).read_bytes() == b"complete"
    assert len(rebuilt) == 1, "the retry must actually rebuild instead of reusing the partial file"


def test_timed_out_sif_build_leaves_no_partial_file_behind(monkeypatch):

    def timing_out_build(cmd, **kw):
        open(cmd[2], "w").close()
        raise subprocess.TimeoutExpired(cmd, 600)

    monkeypatch.setattr(singularity_env, "run_capture", timing_out_build)
    assert singularity_env._get_or_build_sif("docker://python:3.12") == "docker://python:3.12"
    assert not list(singularity_env._get_apptainer_cache_dir().glob("*.sif"))


def test_exit_cleanup_is_limited_to_one_profile_and_process(monkeypatch, tmp_path):
    callbacks = []
    monkeypatch.setattr(singularity_env.atexit, "register", lambda callback, *args: callbacks.append((callback, args)))
    owned = singularity_env._overlay_root()
    foreign = owned.parent / "another-process"
    foreign.mkdir()
    other_home = tmp_path / "other-profile"
    other_home.mkdir()
    monkeypatch.setattr(singularity_env, "get_elnox_home", lambda: other_home)
    other_profile = singularity_env._overlay_root()
    callback, args = callbacks[0]
    callback(*args)
    assert not owned.exists()
    assert foreign.is_dir() and other_profile.is_dir()


def test_disk_warning_counts_scratch_dirs(monkeypatch):
    overlay = singularity_env._overlay_root()
    (overlay / "blob").write_bytes(b"x" * 2048)
    singularity_env._disk_usage_cache.clear()
    monkeypatch.setenv("TERMINAL_DISK_WARNING_GB", "0.000001")
    assert singularity_env.check_disk_usage_warning() is True
    singularity_env._disk_usage_cache.clear()
    monkeypatch.setenv("TERMINAL_DISK_WARNING_GB", "500")
    assert singularity_env.check_disk_usage_warning() is False


def test_build_credentials_only_reach_the_matching_registry(monkeypatch):
    monkeypatch.setenv("SINGULARITY_REGISTRY_HOST", "private.example")
    monkeypatch.setenv("APPTAINER_DOCKER_USERNAME", "reviewer")
    monkeypatch.setenv("APPTAINER_DOCKER_PASSWORD", "fixture-registry-password")
    monkeypatch.setenv("OPENAI_API_KEY", "unrelated-fixture-key")
    seen = []

    def fail(cmd, **kwargs):
        seen.append(kwargs["env"])
        return SimpleNamespace(returncode=1, stderr="denied")

    monkeypatch.setattr(singularity_env, "run_capture", fail)
    with pytest.raises(RuntimeError, match="Authenticated Singularity image build failed"):
        singularity_env._get_or_build_sif("docker://private.example/repo:1")
    assert seen[0]["APPTAINER_DOCKER_PASSWORD"] == "fixture-registry-password"
    assert "OPENAI_API_KEY" not in seen[0]
    assert singularity_env._get_or_build_sif("docker://public.example/repo:1") == "docker://public.example/repo:1"
    assert "APPTAINER_DOCKER_PASSWORD" not in seen[1]
    assert "APPTAINER_DOCKER_PASSWORD" not in singularity_env._apptainer_env()
