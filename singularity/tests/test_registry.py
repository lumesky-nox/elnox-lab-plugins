"""Check that native elnox resolves the plugin and reads its backend classification."""

import pytest

from agent import terminal_env_registry as reg
import singularity_plugin

class _Ctx:
    def register_terminal_environment_provider(self, provider):
        reg.register_provider(provider)


@pytest.fixture
def registered():
    previous = reg.snapshot_registration("singularity")
    singularity_plugin.register(_Ctx())
    current = reg.get_provider("singularity")
    yield current
    reg.restore_registration("singularity", current, previous)


def test_backend_resolves_and_core_reads_its_flags(registered):
    assert registered is not None and registered.name == "singularity"
    assert "singularity" in reg.plugin_backend_names()
    assert reg.provider_flag("singularity", "is_container") is True
    assert reg.provider_flag("singularity", "supports_streams") is True
    from tools.approval import _should_skip_container_guards
    assert _should_skip_container_guards("singularity") is True
