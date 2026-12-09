#!/usr/bin/env python3
"""Copy the two retired plugin stores into an offline elnox installation.

Run with no gateway, desktop or worker serving the installation. The default
prints the plan. --apply copies into private, staged destinations and leaves
the original data available for recovery.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager, nullcontext
import filecmp
import hashlib
import os
from pathlib import Path
import re
import shutil
import stat
import tempfile


MOBILE = "elnox-mobile-app-connector"
PROFILE_NAME = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}")


def security_dir(plugin_id: str) -> str:
    return f"agent-plugin-{plugin_id}-{hashlib.sha256(plugin_id.encode()).hexdigest()[:8]}"


def exists(path: Path) -> bool:
    return os.path.lexists(path)


def inspect(path: Path, *, directory: bool):
    info = path.lstat()
    if (getattr(info, "st_file_attributes", 0) & getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0)
            or not (stat.S_ISDIR(info.st_mode) if directory else stat.S_ISREG(info.st_mode))):
        raise ValueError(f"Unexpected file type: {path}")
    if hasattr(os, "geteuid") and info.st_uid != os.geteuid():
        raise ValueError(f"Path is not owned by the current account: {path}")
    if not directory and info.st_nlink != 1:
        raise ValueError(f"Refusing a linked source file: {path}")
    return info


def files_under(root: Path):
    inspect(root, directory=True)

    def cannot_scan(error):
        raise error

    for directory, children, files in os.walk(root, followlinks=False, onerror=cannot_scan):
        for name in children:
            inspect(Path(directory) / name, directory=True)
        for name in files:
            item = Path(directory) / name
            inspect(item, directory=False)
            yield item.relative_to(root), item


def plan(home: Path, *, root: bool) -> dict[Path, dict[Path, Path]]:
    data = home / "plugin-data"
    if exists(data):
        inspect(data, directory=True)
    staged = {}
    old_security = data / security_dir("hermes-security")
    if exists(old_security):
        staged[data / security_dir("elnox-security")] = dict(files_under(old_security))

    pairs = {
        data / "hermes-mobile-push" / "pairing.json": "pairing.json",
        data / "hermes-mobile-device-access" / "bridge.db": "bridge.db",
        data / "hermes-mobile-device-access" / "bridge.db-wal": "bridge.db-wal",
    }
    if root:
        # Match the previous connector: prefer its data directory and use the
        # pre-plugin-storage key only when the current file has never existed.
        pairs[data / "hermes-mobile-push" / "preview_key"] = "preview_key"
        pairs[home / "plugins" / "hermes-mobile-push" / "preview_key"] = "preview_key"
    mobile = {}
    for source, leaf in pairs.items():
        relative = Path(leaf)
        if relative in mobile:
            continue
        # Check parents even when the leaf is absent, so a link cannot redirect reads.
        for parent in source.parents:
            if parent == home:
                break
            if exists(parent):
                inspect(parent, directory=True)
        if exists(source):
            inspect(source, directory=False)
            mobile[relative] = source
    if Path("bridge.db-wal") in mobile and Path("bridge.db") not in mobile:
        raise ValueError(f"Device WAL without its database in {home}")
    if mobile:
        staged[data / MOBILE] = mobile
    return staged


def publish(target: Path, sources: dict[Path, Path]) -> None:
    target.parent.mkdir(mode=0o700, exist_ok=True)
    inspect(target.parent, directory=True)
    with tempfile.TemporaryDirectory(prefix=".native-plugin-state-", dir=target.parent) as staging:
        tree = Path(staging) / "state"
        tree.mkdir(mode=0o700)
        for relative, source in sources.items():
            dest = tree / relative
            dest.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
            with source.open("rb") as incoming, os.fdopen(
                os.open(dest, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb"
            ) as outgoing:
                shutil.copyfileobj(incoming, outgoing)
        if exists(target):
            raise ValueError(f"Destination appeared during migration: {target}")
        tree.rename(target)


@contextmanager
def migration_lock(root: Path):
    lock = root / ".elnox-native-state-migration.lock"
    lock.mkdir(mode=0o700)
    try:
        yield
    finally:
        lock.rmdir()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="Existing elnox installation root")
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    root = args.root.expanduser().absolute()
    try:
        if (any(part.lower() in {".hermes", "hermes"} for part in root.parts[1:])
                or root.resolve(strict=True) != root or root.parent.name == "profiles"):
            raise ValueError("Specify the real path of an elnox installation root")
        inspect(root, directory=True)
        inspect(root / "config.yaml", directory=False)
        with migration_lock(root) if args.apply else nullcontext():
            moves = plan(root, root=True)
            profiles = root / "profiles"
            if exists(profiles):
                inspect(profiles, directory=True)
                for home in sorted(profiles.iterdir()):
                    if PROFILE_NAME.fullmatch(home.name) and home.is_dir():
                        inspect(home, directory=True)
                        moves.update(plan(home, root=False))
            pending = {}
            for dest, sources in moves.items():
                if not exists(dest):
                    pending[dest] = sources
                    continue
                written = dict(files_under(dest))
                if (written.keys() != sources.keys()
                        or any(not filecmp.cmp(written[item], source, shallow=False) for item, source in sources.items())):
                    raise ValueError(f"Destination differs, no data overwritten: {dest}")
            for dest, sources in pending.items():
                print(f"{dest}: {len(sources)} files")
                if args.apply:
                    publish(dest, sources)
    except (OSError, ValueError) as exc:
        parser.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
