"""Profile-local plugin storage. ELNOX_HOME, not a profile label, is the boundary."""
import hashlib
import os
from pathlib import Path

PLUGIN_ID = 'hermes-security'


def data_namespace(plugin_id=PLUGIN_ID):
    """Mirror elnox_cli PluginState's directory name so the standalone CLI shares the tools' store."""
    slug = ''.join(ch if ch.isascii() and (ch.isalnum() or ch in '_-') else '-' for ch in plugin_id.lower())
    slug = slug.strip('-_') or 'plugin'
    return f"agent-plugin-{slug}-{hashlib.sha256(plugin_id.encode('utf-8')).hexdigest()[:8]}"


def resolve_data_dir(ctx=None):
    if ctx is not None and getattr(ctx, 'state', None) is not None:
        return Path(ctx.state.data_dir)
    try:
        from elnox_cli.plugins_state import PluginState
    except ImportError:
        try:
            from elnox_constants import get_elnox_home
        except ImportError:
            configured = os.environ.get('ELNOX_HOME', '').strip()
            suffix = os.environ.get('ELNOX_DATA_DIR_SUFFIX', '')
            if configured:
                home = Path(os.path.expanduser(os.path.expandvars(configured)))
            elif os.name == 'nt':
                local = os.environ.get('LOCALAPPDATA', '').strip()
                base = Path(local) if local else Path.home() / 'AppData' / 'Local'
                home = base / ('elnox' + suffix)
            else:
                home = Path.home() / ('.elnox' + suffix)
        else:
            home = get_elnox_home()
        return home / 'plugin-data' / data_namespace()
    return Path(PluginState(PLUGIN_ID).data_dir)
