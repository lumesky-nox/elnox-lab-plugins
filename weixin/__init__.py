"""weixin — Weixin (personal WeChat) gateway platform for elnox agent (official plugin).

Formerly built into hermes-agent core (``plugins/platforms/weixin``). Everything a migrated install relies on
is unchanged: platform name ``weixin``, the ``WEIXIN_*`` env vars, the ``platforms.weixin`` config keys, the
QR login's ``weixin/accounts`` files and ``elnox gateway setup`` → Weixin.

The plugin registers through the native ``ctx.register_platform`` API.
"""

from .adapter import register

__all__ = ["register"]
