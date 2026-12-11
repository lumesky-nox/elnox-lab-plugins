"""Profile-local plugin storage. ELNOX_HOME, not a profile label, is the boundary."""
import hashlib
import os
from pathlib import Path

PLUGIN_ID = 'elnox-security'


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
        suffix = os.environ.get('ELNOX_DATA_DIR_SUFFIX', '')
        if os.name == 'nt':
            local = os.environ.get('LOCALAPPDATA', '').strip()
            base = Path(local) if local else Path.home() / 'AppData' / 'Local'
            default = base / ('elnox' + suffix)
        else:
            default = Path.home() / ('.elnox' + suffix)
        home = Path(os.environ.get('ELNOX_HOME', '').strip() or default).expanduser()
        return home / 'plugin-data' / data_namespace()
    return Path(PluginState(PLUGIN_ID).data_dir)
