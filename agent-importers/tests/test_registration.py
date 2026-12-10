"""Check the native import commands, their flags and the shipped OpenClaw skill."""

from __future__ import annotations

import argparse

import pytest

import agent_importers_plugin


class RecordingCtx:
    def __init__(self):
        self.cli = []
        self.skills = []

    def register_cli_command(self, **kwargs):
        self.cli.append(kwargs)

    def register_skill(self, **kwargs):
        self.skills.append(kwargs)


def _register() -> RecordingCtx:
    ctx = RecordingCtx()
    agent_importers_plugin.register(ctx)
    return ctx


def _parser(ctx: RecordingCtx) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="command")
    for cmd in ctx.cli:
        sub = subparsers.add_parser(cmd["name"])
        cmd["setup_fn"](sub)
        sub.set_defaults(func=cmd["handler_fn"])
    return parser


def test_registers_import_agent_with_cores_flags():
    ctx = _register()
    cmd = ctx.cli[0]
    assert cmd["name"] == "import-agent"
    parser = _parser(ctx)
    args = parser.parse_args(["import-agent", "codex", "--source", "/x", "--dry-run", "--overwrite", "-y"])
    assert (args.agent, args.source, args.dry_run, args.overwrite, args.yes, args.sync) == (
        "codex", "/x", True, True, True, False)
    assert parser.parse_args(["import-agent", "--sync"]).sync is True
    with pytest.raises(SystemExit):
        parser.parse_args(["import-agent", "windsurf"])


def test_registers_claw_and_skill():
    ctx = _register()
    assert [c["name"] for c in ctx.cli] == ["import-agent", "claw"]
    (skill,) = ctx.skills
    assert skill["name"] == "openclaw-migration"
    assert skill["path"].read_text(encoding="utf-8").startswith("---\nname: openclaw-migration\n")


def test_import_agent_openclaw_takes_the_claw_migrate_flags():
    parser = _parser(_register())
    args = parser.parse_args([
        "import-agent", "openclaw", "--preset", "user-data", "--migrate-secrets", "--no-backup",
        "--source", "/oc", "--workspace-target", "/ws", "--skill-conflict", "rename",
        "--overwrite", "--dry-run", "-y"])
    assert (args.agent, args.preset, args.migrate_secrets, args.no_backup, args.source,
            args.workspace_target, args.skill_conflict, args.overwrite, args.dry_run, args.yes) == (
        "openclaw", "user-data", True, True, "/oc", "/ws", "rename", True, True, True)
    with pytest.raises(SystemExit):
        parser.parse_args(["import-agent", "openclaw", "--preset", "everything"])


def test_claw_migrate_and_cleanup_parse():
    parser = _parser(_register())
    migrate = parser.parse_args(["claw", "migrate", "--dry-run"])
    assert (migrate.claw_action, migrate.preset, migrate.skill_conflict, migrate.migrate_secrets,
            migrate.no_backup) == ("migrate", "full", "skip", False, False)
    full = parser.parse_args(["claw", "migrate", "--preset", "full", "--migrate-secrets", "--yes"])
    assert (full.preset, full.migrate_secrets, full.yes) == ("full", True, True)
    for spelling in ("cleanup", "clean"):
        cleanup = parser.parse_args(["claw", spelling, "--source", "/oc", "--dry-run", "-y"])
        assert (cleanup.claw_action, cleanup.source, cleanup.dry_run, cleanup.yes) == (
            spelling, "/oc", True, True)


def test_native_discovery_registers_commands_and_skill(tmp_path):
    """Loaded the way users get it: copied into the profile's plugins/ and enabled in config.yaml."""
    import shutil

    from elnox_cli.plugins import PluginManager

    home = tmp_path / ".elnox"
    shutil.copytree(agent_importers_plugin.__path__[0], home / "plugins" / "agent-importers",
                    ignore=shutil.ignore_patterns("tests", "__pycache__", ".pytest_cache"))
    (home / "config.yaml").write_text("plugins:\n  enabled: [agent-importers]\n", encoding="utf-8")
    manager = PluginManager()
    manager.discover_and_load()
    assert {"import-agent", "claw"} <= manager._cli_commands.keys()
    assert "agent-importers:openclaw-migration" in manager._plugin_skills
