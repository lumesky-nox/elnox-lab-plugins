# Plugin compatibility and independence

The [native identity migration](native-identity-migration.md) supersedes the historical Hermes naming and now requires an explicit Singularity image.

Source review began from plugins `debd819a3ef167556dcd6bc3d90fc4a7203a0fe9` on `main` and application `ce9d6d62c382b4db636e78a97170c9e8e352b1be` on `elnox-development`. Both remote branch tips matched before work began. See the [import baseline](rebranding-record.md), [original inventory](source-inventory.tsv), [rebrand ledger](rebranding-ledger.tsv), and [manifest inventory](manifest-review.tsv).

The reviewed compatibility checkpoints were published to their original branches before the final cleanup, at `c85a6f4917c759f8fbef7762f923c5d5a3b7f86c` for plugins and `7abe65381c5049dec8bb5273fd6842bf37e9dd00` for the application. The [final dependency audit](final-dependency-audit.md) records coverage for all 28 plugins, the remaining dependencies, and the later plugin-only changes. Use it for current Phase 4 prerequisites and risk notes.

## Engineering ledger

| Issue | Root cause and change | Expected behavior, security and remaining dependencies | Commit |
| --- | --- | --- | --- |
| Claude DirectSDK child credentials | `directsdk_setup.py` used a retired private environment module and returned the original env on import failure. It now uses `elnox_subprocess_env` and `elnox_consumed_credentials`. `directsdk.py` sends explicit and inherited environments through the filter. `login_pool.py` reports a blocked probe without treating the login as invalid. Version and setup probes are filtered. | Failures block the child spawn. The filter removes profile credentials, declared secrets, legacy Hermes environment entries, Anthropic API keys and vault bootstrap values before working Claude-specific credentials are applied. Explicit relay overrides pass the existing HTTPS/loopback policy. Test fixtures now use an isolated elnox home. Phase 4 must exercise both process modes. | `f3d692b5e74b972b7ec50799d03de0cd74787d52`, `a99ea423a0cbf1e65e4121811a7b71468df2a2da` |
| Google AI Ultra | `google/account_auth.py` formerly defaulted to Nous's OAuth registration and retrieved and rotated its client secret through Nous Portal. It now requires scoped, explicitly approved operator registration, refuses the known upstream client ID, and binds exchanges and refresh to the configured client and Google's token endpoint. `account.py`, `account_client.py` and account status reject grants belonging to another client, including in cached inference clients. | Inactive by default. Google must approve the operator's client for the actual API and scope, independently of the local approval flag. PKCE, nonce checks, DPoP, secure account storage, refresh, expiration, sign-out and revocation remain. `google/api_key.py` is byte-identical to the baseline. Tests use fake credentials and transports. | `cc75189ce5b70979e7a9669f3e79f4b8098eb314`, `aeef51cfc22e3f59feafc36b3fb84df28617d826` |
| Legacy profile and environment resolution | Standalone routing ledger, OpenClaw importer and Security storage now use the host's active profile or an elnox-only standalone path. The importer invokes profile commands with `ELNOX_HOME`. MCP Serve and Mobile Connector use host profile resolution. Bubblewrap masks the normal elnox root and the legacy Hermes root. For Google, the file fallback uses `~/.config/elnox` and still rejects unsafe workspace paths. | A fresh elnox profile defaults to its own directories. Explicit paths and plugin storage names remain supported. No migration runs automatically. Credible legacy identifiers remain where consumed by the plugin rather than the host. | `9792228b47e5bb4a7d9bb23f45348ade3fd5f657`, `89de9784c9b725a4667a7155c8ef4a4fcab549fd`, `cc75189ce5b70979e7a9669f3e79f4b8098eb314` |
| Host context and private imports | Updated verified session, language, Kanban, cron-worker, quiet and redaction keys in Advanced Delegation, Claude DirectSDK, Feishu, Mobile Connector, Security, Langfuse, MCP Serve and Weixin. Resolved moved functions in Bubblewrap, Singularity, Camofox, Feishu, Google Meet, MCP Serve, QQ Bot, Teams Pipeline and Weixin using the pinned implementation and its move table. | Matches the pinned host's helper and session contracts. These private helper names can still move on later host revisions. Phase 4 must exercise feature paths, not just discovery. | `9792228b47e5bb4a7d9bb23f45348ade3fd5f657`, `89de9784c9b725a4667a7155c8ef4a4fcab549fd`, `f28f6502ff4b4bb106ae22a65e1c6d263fc35413` |
| X Chat lock release | `xchat/adapter.py` now takes `release_scoped_lock(scope, identity)` from `gateway.status_scoped_locks`. | The same scope and token-derived identity reach the same lock implementation with the existing failure behavior. | `f28f6502ff4b4bb106ae22a65e1c6d263fc35413` |
| Private plugin source and catalog | `elnox_cli/plugin_catalog.py` was suppressing all repositories owned by NousResearch for disk entries and did not apply that filter to cached entries. Both apply the same exact upstream collection exclusion. The existing explicit Git source accepts `lumesky-nox/elnox-lab-plugins#<directory>`, including with `--ref <reviewed SHA>`. | Independent repositories remain eligible. An explicit install uses only the given source and the existing removal, admission, Git authentication and pinning checks. No private catalog entries, public endpoint, credentials or automatic fallback were added. | Application `892436809be73fa7898d8cbb79a543853b90c27a` |
| Mobile relay credential binding | The connector formerly combined partial configuration and stored key material, including across changed relay URLs and potentially unscoped requests. `push/pairing.py` now resolves credentials for the bound profile, checks that a stored key belongs to the effective URL, and refuses to reuse a stored key when a pairing changes URLs. Dashboard and background paths use elnox profile helpers. | A complete operator pair works through existing config or secret scope. Incomplete or incompatible pairs disable delivery. Stored pairs need explicit unpair and re-pair to change relay URLs. The HTTPS/loopback rule, redirect security, mobile protocol, device authorization, notification encryption and storage paths remain. A compatible mobile client, relay, APNs/FCM registration and operator keys are external dependencies. | `89de9784c9b725a4667a7155c8ef4a4fcab549fd` |
| Singularity upstream image | The default uses `elnox_cli/config_defaults.py::DEFAULT_SANDBOX_IMAGE`. The plugin already accepts a per-task override, `terminal.singularity_image` or `TERMINAL_SINGULARITY_IMAGE`. Updated only moved host imports. The replacement specification below uses the existing recipe. | An operator can point at an independently produced SIF with equivalent capabilities. The upstream default remains when no override is set. An unavailable image is an error. The recipe and artifacts still need Phase 4 validation. | `f28f6502ff4b4bb106ae22a65e1c6d263fc35413` |
| Manifest and provider floors | Reviewed all 28 manifests against their native and portable loaders. Native discovery already uses `requires_hermes_error`, but separate provider discovery skipped it. `providers/__init__.py` now applies that same helper before importing installed provider code and records the refusal. | Manifests, identities, extension keys, registrations, permissions and dependencies retain their baseline values. Runtime floors use `get_version_info().base_version` from an install stamp or Git release history. Package metadata `0.0.0` is not the comparison value. The reference remote currently advertises no release tags. The existing host behavior for unknown versions was retained. Verify packaged release identity in Phase 4. | Application `80cfe5f791e093016f96e55bfb6ec0f35ae3909f`, `7abe65381c5049dec8bb5273fd6842bf37e9dd00` |

## Private distribution

Existing Git authentication handles the explicit private source. A development install can use a credential helper or an authorized SSH identity and an exact commit available to that identity. The explicit source syntax bypasses bare-name catalog lookup and still uses the host's normal admission and removed-entry checks. For distribution to other users, provide an authenticated release source accessible to each operator or a public release source with reviewed, pinned commits. This phase did not create catalog pins for unavailable local commits or change access to either repository.

For the private Phase 4 candidate, use a directory from [manifest-review.tsv](manifest-review.tsv) and the full reviewed plugin commit as the release pin:

```bash
elnox --profile "$profile" plugins install "lumesky-nox/elnox-lab-plugins#$plugin_dir" --ref "$plugin_commit"
```

Here `profile`, `plugin_dir` and `plugin_commit` are operator-supplied values. For authorized SSH use `git@github.com:lumesky-nox/elnox-lab-plugins.git#$plugin_dir` with the same pin. The installer uses the explicit URL for the clone and exact checkout, records the revision and retains admission and removal checks. A clone or ref failure stops the request. Keep credentials in the Git credential helper or SSH agent. Do not put tokens in an install URL. Automatic bare-name installs, including first-time Agent Importers setup, still need an accessible approved catalog pin or a prior explicit install. No catalog feed, public release or access change was prepared.

## Singularity replacement specification

Use the application's existing `docker/sandbox-desktop.Dockerfile` as the source of the independent replacement. The specification below comes from that source, not an inspection of a published registry image.

- Python 3.13 and Node.js 26 from the `nikolaik/python-nodejs` base in the current recipe. Preserve Bash and common command tools, including jq, ripgrep, fd, rsync, procps, CA certificates and locales.
- For Bot Screen, browser and computer use, retain TigerVNC, individual Xfce components, D-Bus/X11, fonts and GUI libraries. Preserve headed Chromium under `/opt/playwright`, the architecture-specific SHA-256 verification for the pinned cua-driver binary, and Pillow for screen capture.
- Retain the unprivileged desktop user and its 0700 XDG runtime directory. Validate display startup, browser sandboxing, and host-site bind and resource policies before using the image. The Singularity plugin itself starts rootless containers with its existing bind and overlay policies.
- Build and verify on each intended architecture in Phase 4, with image digests, package provenance and reproducible SIF inputs recorded by the operator. Use an absolute local SIF in `terminal.singularity_image` for an operator-owned image. An OCI source can be used only after a release source exists and registry access is authorized.

### Phase 4 image configuration

Use the [recipe at application `7abe6538`](https://github.com/lumesky-nox/elnox-lab/blob/7abe65381c5049dec8bb5273fd6842bf37e9dd00/docker/sandbox-desktop.Dockerfile) and its [desktop smoke script](https://github.com/lumesky-nox/elnox-lab/blob/7abe65381c5049dec8bb5273fd6842bf37e9dd00/docker/sandbox-desktop-smoke.sh). The recipe SHA-256 is `0c10d0111db3501acd9c12cd0580545c331f2db62a59232d5378b40a64f1e377`. The existing publishing workflow is scoped to the upstream repository. Use the recipe directly in an owner-controlled builder when authorized, with a reviewed `SANDBOX_BASE` digest for each platform. Record the resolved package and browser versions, the build inputs and OCI digest, then convert that artifact to a SIF and record its SHA-256 and architecture. Test the converted SIF on each target site. No image has been built, pulled or published for this preparation.

```yaml
terminal:
  backend: singularity
  singularity_image: /path/to/qualified/sandbox-desktop.sif
```

Replace the sample path after approving the artifact. An approved private OCI digest can also be supplied through the same setting. Its registry credentials are scoped by `SINGULARITY_REGISTRY_HOST` as described in the [plugin configuration](../../singularity/README.md#scratch-and-registry-credentials). The migration retired the implicit upstream image for this plugin. An unconfigured profile refuses Singularity startup. Test shell tools and Python/Node, overlays, read-only binds, resource limits, the headed browser and computer-use stack. On this host, sandbox desktop streams require a trusted profile using `plugins.isolation: in_process`. Host-isolated plugins cannot hand the stream to the application's desktop. That existing boundary stays in force.

## Remaining dependencies and risks

- Google must approve the exact OAuth client, granted scope and per-user-quota endpoint. A locally configured flag records operator approval and cannot confer access. Gemini API-key authentication is separate.
- Mobile push and wake need the target iOS/Android client, matching signing and notification entitlements, and a compatible operator-managed relay. Legacy Desktop sidecars now use the host's redacted human-input observer for approval, clarify and sudo notifications that open the chat. They still lack the gateway's answerable request IDs and the equivalent secret/vault prompt hook.
- An operator-owned compatible Singularity image has yet to be built and validated. Configure an approved image before starting the plugin.
- Claude child filtering uses the current host policy and scoped credential catalog. Re-authentication, scoped secret hydration and host-private interfaces still need runtime verification. The existing Claude Code subscription and vendor behavior are external to elnox.
- Spotify's Nous-hosted documentation URL is informational. Nous attribution, stored protocol labels, existing env keys owned by plugins, original source records and the `com.nousresearch.elnox` loader key remain.

## Phase 4 verification

1. Run each of the 28 plugins through real discovery, enable/disable, install/update, and where relevant the CLI, gateway and desktop entry points. Use disposable profiles and confirm isolation in a multiplexed gateway. Verify that runtime release floors reject a too-new ordinary plugin and a too-new model provider before code import.
2. Exercise Claude turn, version, discovery, login-status and usage child processes with stub credentials. Check inherited and explicit env values, legacy namespaces, a declared custom provider key, secret-scope errors, missing policy, permitted proxy/CA settings and pooled login. Confirm no process starts on filtering failure.
3. Exercise Gemini API-key authentication independently. Use mocks for missing, unapproved or mismatched Google clients, previous-client tokens, redirect and endpoint restrictions, account storage, DPoP, nonce and clock-skew refresh, expiration, sign-out, and disconnect. Run a live Google AI Ultra check only with approved credentials and provider access.
4. Exercise fresh and named profile paths, no implicit legacy-home reads or writes, imports with explicit targets, Bubblewrap root masking, Camofox navigation safeguards, platform approval and media handling, Google Meet worker env, Teams transcription, MCP send, and X Chat lock release and reconnect.
5. Check catalog disk and cache behavior, explicit Git source and SHA with and without private access, and the removal and consent paths. Check that a failed explicit private install never tries the original collection.
6. Verify mobile pairing, conflicting and incomplete URL/key pairs, redirect containment, cross-profile isolation, encrypted notification and Live Activity content, queue leases and wake delivery using an authorized relay and devices.
7. Qualify the Singularity override, owner-only overlays and cleanup, read-only bind mounts, registry-scoped builds, filtered subprocess environment, shell, desktop, headed browser and computer-use paths on the intended HPC hosts and SIF variants.

Static verification covered Git integrity, Python source parsing, manifest comparisons, and the source paths and host names identified above. No plugin/application code, builds, tests, linters, or type checkers ran.

## Changed files and line counts

The table shows per-file additions and deletions against each recorded starting revision. The compatibility record itself is tracked by the final documentation commit.

### Plugin repository

| Path | Added | Removed |
| --- | ---: | ---: |
| `advanced-delegation/model_map.py` | 2 | 2 |
| `advanced-delegation/skills/model-routing/SKILL.md` | 2 | 2 |
| `advanced-delegation/skills/model-routing/scripts/route_ledger.py` | 14 | 10 |
| `agent-importers/cli.py` | 3 | 3 |
| `agent-importers/skills/openclaw-migration/SKILL.md` | 3 | 3 |
| `agent-importers/skills/openclaw-migration/scripts/openclaw_to_elnox.py` | 27 | 9 |
| `bubblewrap/__init__.py` | 1 | 1 |
| `bubblewrap/sandbox.py` | 14 | 12 |
| `camofox/camofox_policy.py` | 2 | 2 |
| `claude-subscription-directsdk/conftest.py` | 4 | 4 |
| `claude-subscription-directsdk/directsdk.py` | 10 | 9 |
| `claude-subscription-directsdk/directsdk_setup.py` | 31 | 49 |
| `claude-subscription-directsdk/login_pool.py` | 6 | 5 |
| `claude-subscription-directsdk/tests/test_directsdk_internal_secret_scrub.py` | 16 | 16 |
| `docs/import/rebranding-record.md` | 2 | 0 |
| `feishu/_i18n.py` | 3 | 3 |
| `feishu/adapter.py` | 2 | 2 |
| `feishu/adapter_choice_cards.py` | 1 | 1 |
| `google-meet/process_manager.py` | 1 | 1 |
| `google/README.md` | 7 | 1 |
| `google/account.py` | 3 | 1 |
| `google/account_auth.py` | 55 | 310 |
| `google/account_client.py` | 6 | 2 |
| `google/account_store.py` | 15 | 6 |
| `google/tests/test_google_plugin.py` | 27 | 2 |
| `hermes-mobile-app-connector/README.md` | 3 | 1 |
| `hermes-mobile-app-connector/dashboard/pair_api.py` | 8 | 25 |
| `hermes-mobile-app-connector/dashboard/push_api.py` | 3 | 6 |
| `hermes-mobile-app-connector/legacy.py` | 3 | 6 |
| `hermes-mobile-app-connector/push/adapter.py` | 15 | 15 |
| `hermes-mobile-app-connector/push/pairing.py` | 34 | 58 |
| `hermes-mobile-app-connector/push/privacy.py` | 3 | 5 |
| `hermes-security/hermes_security/config.py` | 16 | 3 |
| `hermes-security/hermes_security/recovery.py` | 2 | 2 |
| `langfuse/__init__.py` | 2 | 2 |
| `mcp-serve/bridge.py` | 4 | 6 |
| `mcp-serve/elnox_tools.py` | 2 | 2 |
| `qqbot/adapter.py` | 3 | 3 |
| `singularity/__init__.py` | 1 | 1 |
| `singularity/singularity_env.py` | 4 | 4 |
| `teams-pipeline/pipeline.py` | 1 | 1 |
| `weixin/_i18n.py` | 3 | 3 |
| `weixin/adapter.py` | 2 | 2 |
| `xchat/adapter.py` | 1 | 1 |

### Application repository

| Path | Added | Removed |
| --- | ---: | ---: |
| `elnox_cli/plugin_catalog.py` | 5 | 3 |
| `providers/__init__.py` | 12 | 2 |
| `tests/elnox_cli/test_plugin_catalog.py` | 20 | 2 |
| `tests/providers/test_installed_plugin_discovery.py` | 15 | 0 |
