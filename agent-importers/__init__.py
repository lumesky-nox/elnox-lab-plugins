"""agent-importers — ``elnox import-agent`` (and ``elnox claw``) for elnox agent.

Imports another agent's setup (instructions, permission rules, MCP servers, skills, memories) into
the active elnox profile, preview first. Formerly built into hermes-agent core
(``elnox_cli/agent_import.py`` and, for OpenClaw, ``elnox_cli/claw.py`` plus the
``openclaw-migration`` optional skill); the command spellings, their flags and the per-profile sync
manifest (``ELNOX_HOME/import-sync.json``) are unchanged.

Wiring goes only through the public plugin API (``ctx.register_cli_command`` /
``ctx.register_skill``).
"""

from __future__ import annotations

from pathlib import Path

from .cli import (CLAW_DESCRIPTION, CLAW_HELP, DESCRIPTION, HELP, handle_claw_cli, handle_cli,
                  setup_claw_cli, setup_cli)

_SKILL_MD = Path(__file__).resolve().parent / "skills" / "openclaw-migration" / "SKILL.md"


def register(ctx) -> None:
    """Plugin entry point — called by the elnox plugin loader."""
    ctx.register_cli_command(name="import-agent", help=HELP, description=DESCRIPTION,
                             setup_fn=setup_cli, handler_fn=handle_cli)
    ctx.register_cli_command(name="claw", help=CLAW_HELP, description=CLAW_DESCRIPTION,
                             setup_fn=setup_claw_cli, handler_fn=handle_claw_cli)
    ctx.register_skill(
        name="openclaw-migration", path=_SKILL_MD,
        description="Guided OpenClaw → elnox migration (memories, skills, settings; "
                    "secrets only on request).")


__all__ = ["register"]
