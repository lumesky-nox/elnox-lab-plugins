"""Lazy elnox plugin entry point; importing this file performs no registration."""


def register(ctx):
    """Register the service only when the elnox host requests it."""
    # Relative: elnox loads this directory under a synthetic package name
    # (e.g. elnox_plugins.<slug>), so `elnox_security` is not on sys.path.
    from .elnox_security import plugin

    return plugin.register(ctx)
