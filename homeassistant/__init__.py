"""Home Assistant — Home Assistant gateway platform + smart-home tools for elnox agent.

Formerly built into hermes-agent core (``plugins/platforms/homeassistant`` and
``tools/homeassistant_tool.py``). Everything a migrated install relies on is unchanged: platform name
``homeassistant``, toolset ``homeassistant``, tools ``ha_list_entities`` / ``ha_get_state`` /
``ha_list_services`` / ``ha_call_service``, env vars ``HASS_TOKEN`` / ``HASS_URL`` /
``HASS_HOME_CHANNEL`` and the ``platforms.homeassistant.extra`` config keys.

Wiring goes only through the public plugin API (``ctx.register_platform`` / ``ctx.register_tool``).
"""

from __future__ import annotations

from gateway.platforms._shared import env_is_connected, seed_extra_from_env

from .adapter import HomeAssistantAdapter, _standalone_send, check_ha_requirements, validate_ha_config
from .tools import register_tools

PLATFORM_NAME = "homeassistant"


def _parse_target_ref(target_ref: str):
    target = target_ref.strip()
    return (target, None) if target else None


def _env_enablement() -> dict:
    """Seed ``platforms.homeassistant.extra`` from env when enabled via HASS_TOKEN alone.

    ``HASS_URL`` -> ``extra["url"]``; ``HASS_HOME_CHANNEL`` (+ ``HASS_HOME_CHANNEL_NAME``) -> home channel
    used by cron ``deliver=homeassistant``.
    """
    return seed_extra_from_env([("HASS_URL", "url", None)], home_env="HASS_HOME_CHANNEL")


def _platform_kwargs() -> dict:
    return dict(
        name=PLATFORM_NAME,
        label="Home Assistant",
        adapter_factory=HomeAssistantAdapter,
        check_fn=check_ha_requirements,  # passive: aiohttp importable
        validate_config=validate_ha_config,
        is_connected=env_is_connected("HASS_TOKEN"),
        required_env=["HASS_TOKEN"],
        install_hint="pip install aiohttp",
        standalone_sender_fn=_standalone_send,  # out-of-process cron delivery via notify.<target>
        max_message_length=HomeAssistantAdapter.MAX_MESSAGE_LENGTH,
        emoji="🏠",
        allow_update_command=True,
        env_enablement_fn=_env_enablement,
        cron_deliver_env_var="HASS_HOME_CHANNEL",
        parse_target_ref_fn=_parse_target_ref,
        # Events come from the Home Assistant instance authenticated by HASS_TOKEN.
        trusted_inbound=True,
        display_tier="minimal",
        shared_env_prefixes=("HASS_",),
    )


def register(ctx) -> None:
    """Plugin entry point — called by the elnox plugin loader."""
    ctx.register_platform(**_platform_kwargs())
    register_tools(ctx)


__all__ = ["register", "register_tools", "HomeAssistantAdapter"]
