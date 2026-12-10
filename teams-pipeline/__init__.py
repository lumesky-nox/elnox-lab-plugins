"""Teams meeting pipeline plugin.

Registers the operator CLI (invoked by the agent via the terminal tool; no model tools) and a
``msgraph_webhook`` platform handler that binds the pipeline runtime to the Graph webhook adapter.
"""

from __future__ import annotations

import logging

from . import runtime
from .cli import register_cli, teams_pipeline_command

logger = logging.getLogger(__name__)


def _bind_msgraph(native, adapter) -> None:
    if runtime.bind_adapter(adapter):
        logger.info("Teams pipeline runtime bound to msgraph webhook ingress")


def register(ctx) -> None:
    ctx.register_cli_command(
        name="teams-pipeline",
        help="Inspect and operate the Microsoft Teams meeting pipeline",
        setup_fn=register_cli,
        handler_fn=teams_pipeline_command,
        description=(
            "Operator CLI for the Microsoft Teams meeting pipeline. "
            "Lists jobs, inspects stored runs, replays jobs, validates Graph "
            "setup, and maintains Graph subscriptions."
        ),
    )
    ctx.register_platform_handler("msgraph_webhook", _bind_msgraph)
