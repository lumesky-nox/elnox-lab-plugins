# Contributing to the Elnox plugins

The repository keeps one plugin per top-level plugin directory. Native plugins declare a `plugin.yaml`; portable packages use `plugin.json`, with MCP declarations and skills where applicable. Keep package metadata, runtime entry points, tests, and the existing README in sync.

Use a local Elnox checkout when tests need the host code. For example, from the Spotify plugin folder with the app and plugin repositories checked out side by side:

```bash
PYTHONPATH=../../elnox python -m pytest -q
```

Report the plugin name and the steps needed to reproduce an issue. Remove credentials and personal data from logs before sharing them. See [LICENSE](LICENSE) for licensing.
