# Final plugin dependency audit

This source audit covers all 28 imported plugins against elnox application commit `7abe65381c5049dec8bb5273fd6842bf37e9dd00`. The preceding compatibility checkpoints were reviewed and pushed before the cleanup began. The plugin cleanup starts from `c85a6f4917c759f8fbef7762f923c5d5a3b7f86c`. The application received no additional changes. See the [compatibility record](compatibility-record.md) for the earlier work and the Singularity replacement specification.

**Result.** The final local operational dependency (A1) was resolved in source. The Nous-hosted Singularity image default (D1) remains. Seventeen deliberately retained compatibility contracts are counted by row, grouping related keys and protocol fields. All 28 manifests, all 30 tracked images, the legal notices, the original provenance ledger and the Gemini API-key implementation remain byte-for-byte identical to the compatibility starting revision. No collection banner was added.

## Remaining dependencies and risks

| Class | Plugin and affected source | Dependency, disposition and impact | Phase 4 |
| --- | --- | --- | --- |
| D1 | Singularity, [provider](../../singularity/provider.py), [runtime](../../singularity/singularity_env.py) and application `elnox_cli/config_defaults.py` | The default is `docker://nousresearch/hermes-sandbox:desktop`. Set `terminal.singularity_image` or `TERMINAL_SINGULARITY_IMAGE` to an owner-supplied compatible image or local SIF. The default still depends on the upstream registry image. Replacement needs a trusted build, compatible CLI/desktop/browser capabilities, recorded digests, and site and architecture validation. | Yes. Qualify the replacement using the recipe and requirements in the [compatibility record](compatibility-record.md#singularity-replacement-specification). |
| D2 | Google AI Ultra, [account auth](../../google/account_auth.py), [account client](../../google/account_client.py) and [account store](../../google/account_store.py) | Google must approve the operator-owned Desktop OAuth registration and access to the required scope and API. Configure scoped `GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET`, and set `ELNOX_GOOGLE_AI_ULTRA_APPROVED=true` following approval. The local flag cannot grant Google access. Without approved credentials, retain the disabled account path or exercise it with mocks. Gemini API-key mode uses its independent credentials. | Yes. Exercise fail-closed paths and use live credentials only for an approved client. |
| D3 | Mobile Connector, [pairing](../../hermes-mobile-app-connector/push/pairing.py), [push and wake](../../hermes-mobile-app-connector/push) and [device endpoints](../../hermes-mobile-app-connector/device) | Live use needs a compatible, trusted relay, an operator key, a paired client and APNs/FCM registrations and entitlements. Credential pairs are scoped to the profile and effective relay URL. Delivery, device wakes and sidecar prompt coverage depend on the client, relay and available host hooks. | Yes. Verify encrypted previews, device authorization, cross-profile denial, URL/redirect containment, and approval/question wake delivery including sidecar paths and localized gateway notices. |
| D4 | All imports and application `elnox_cli/plugin_catalog.py`, `elnox_cli/plugins_cmd_install.py` and `elnox_cli/setup_agent_import.py` | The private Git source requires operator access. Install by explicit `lumesky-nox/elnox-lab-plugins#<directory>` plus a reviewed `--ref`, with Git credentials managed by the operator. A bare-name catalog lookup, including the built-in Agent Importers setup offer, cannot discover this collection without approved catalog entries. Preinstall the explicit source for that flow. Shared distribution requires a source reachable by each operator and reviewed pins. | Yes. Verify explicit private install with and without access and confirm the setup offer uses the installed copy. |
| D5 | Native and provider discovery, application `elnox_cli/plugins_manifest.py`, `elnox_cli/version_info.py` and `providers/__init__.py` | The same comparator checks all 21 declared `requires_hermes` constraints against the running elnox base version. Release stamps or Git release history supply the version. The existing permissive behavior for an unknown version remains, so a checkout without release metadata may admit a plugin that a numbered release would reject. | Yes. Supply a build or checkout with a known base version for version-floor checks. Verify both supported and rejected floors before code import. |
| D6 | Provider and service integrations in the coverage table | Claude Code subscription credentials and Anthropic service access, vendor OAuth/apps, vendor API keys, local services and platform packages are operator prerequisites only for the features that use them. No elnox registration or credential was created during this audit. | Yes, using the operator's authorized services or test doubles. |
| D7 | Singularity, [scratch lifecycle and subprocess environment](../../singularity/singularity_env.py) | The exit sweep can still affect another elnox process sharing the same overlay root. The default writable HPC scratch is per OS user. Apptainer subprocesses in this backend can inherit the host environment, including registry authentication and unrelated exported secrets. Use private, separate scratch directories and a trusted local executable with a minimized launcher environment for Phase 4. Cross-process ownership and a credential-aware environment policy need separate engineering. | Yes. Check handlers, binds, reusable overlays and concurrent profiles on the intended site. |
| D8 | Google Meet, [remote node](../../google-meet/node) | The operator-configured remote node permits plain `ws://`. A node token and meeting traffic need a trusted transport. Exercise the remote path with an isolated trusted test network or an operator-managed TLS endpoint. A transport redesign is outside this cleanup. | Yes. Check token admission and profile isolation. |
| D9 | X Chat, [adapter](../../xchat/adapter.py) and application `gateway/status_scoped_locks.py` | Shutdown now releases the acquisition identity even after OAuth rotation. The cross-process scope still uses the existing token prefix. Two different current tokens for the same account can map to separate locks. An account-level design needs separate review. | Yes. Verify handoff, stale locks, refresh, and contention with the old and refreshed token. |
| C | Original legal notices, [import provenance](rebranding-record.md), manifests, compatibility comments, and old verification notes | Historical names, former commands, prior PR references, and legal attribution remain. Spotify's Nous-hosted `DOCS_URL`, the OpenClaw guide link and other vendor/homepage links are informational. The Singularity `hermes_<uuid>` instance label is an opaque local identifier. The application's separate optional Nous provider is outside these plugin authentication paths. | Only confirm user-facing instructions do not route an explicit elnox install to upstream. |
| C / verification | Plugin test harnesses and Security eval tooling | Several existing tests still seed `HERMES_HOME` or use `HERMES_AGENT_REPO` with an old checkout fallback. Run against the pinned elnox checkout with disposable `ELNOX_HOME` fixtures and review the older assertions before relying on the results. Security's `evals.harness` is a plugin-local eval module, and its upstream comparison/provenance scripts are developer tooling. | Yes. Check fixture isolation and module origins before running suites. |

For OpenClaw migrations made before this cleanup, review access to any existing `archive/gateway-config.json` and old `HERMES_GATEWAY_TOKEN` exports. The cleanup protects new archives and leaves existing migration outputs in place. Keep output from older migrations private and rotate any source gateway credential that was exposed. Other legacy archive formats were outside the credential correction.

## Retained compatibility contracts

| ID | Affected source | Reason to retain and verification |
| --- | --- | --- |
| B01 | [Manifest inventory](manifest-review.tsv) and application manifest loaders | Keep `requires_hermes`, `com.nousresearch.elnox`, portable schema identifiers and existing registrations. Loaders and installed metadata consume these keys. Check ordinary and provider discovery in Phase 4. |
| B02 | [MCP Serve bridge](../../mcp-serve/bridge.py) | Preserve the `hermes` server name and client config key, MCP tool names and schemas. The client launches `elnox`. State comes from the active elnox home and session registry. The primary database is `state.db`, with `sessions/sessions.json` under that same profile as the older gateway-routing fallback. The remaining `HERMES_HOME` text in the bridge is a historical comment. Verify both state formats and client routing. |
| B03 | [X Chat adapter](../../xchat/adapter.py) | Retain both Hermes group wake aliases alongside elnox aliases, the explicit pattern override and DM behavior. Verify case, explicit overrides and group versus DM dispatch. |
| B04 | [Advanced Delegation ledger](../../advanced-delegation/skills/model-routing/scripts/route_ledger.py) | Keep the existing explicit `--hermes PATH` option for callers. Executable discovery is `elnox`, paths use the active elnox profile or its standalone fallback, and the child receives `ELNOX_HOME`. Verify profile isolation and explicit overrides. |
| B05 | [Agent Importers](../../agent-importers) | Keep migration source formats, the documented older `claw` alias, and the profile's `import-sync.json` contract. Brand transformations target elnox and preserve source data handling. Verify default and named destinations. |
| B06 | [Hermes Security storage](../../hermes-security/hermes_security/config.py) and provenance | Keep `hermes-security`, its existing namespace hash, and established schema identifiers for existing stored state. The hosted path uses `ctx.state` or `PluginState`; standalone uses `ELNOX_HOME` or the OS-specific elnox default. Verify context, mode and isolation for two profiles. |
| B07 | [Bubblewrap guard](../../bubblewrap/sandbox.py) | Keep the default legacy `.hermes` masking as a protective rule and the older CA-bundle variable for configured environments. `ELNOX_CA_BUNDLE` now goes through the same validated read-only loop. Verify that paths stay masked except for allowed mounts. |
| B08 | [Google Meet worker](../../google-meet/meet_bot.py) and [launcher](../../google-meet/process_manager.py) | `HERMES_MEET_*` and the existing audio-device names connect the launcher, worker, node and operator configuration. The command and profile instructions now use elnox. Verify worker/node interoperability. |
| B09 | [Mobile pairing](../../hermes-mobile-app-connector/push/pairing.py) and [push adapter](../../hermes-mobile-app-connector/push/adapter.py) | Preserve `HERMES_MOBILE_PUSH_*`, the pairing storage layout and delivery IDs consumed by existing configurations, devices and cron jobs. Paths resolve through the selected elnox profile. Verify pairing, update and unpair. |
| B10 | [Mobile preview protocol](../../hermes-mobile-app-connector/push/privacy.py), [device API](../../hermes-mobile-app-connector/device) and [push adapter](../../hermes-mobile-app-connector/push/adapter.py) | Preserve the `hermes` payload key, `hermes-preview-v1` authenticated-data prefix, device-token header and relay User-Agent used by compatible clients and relays. Verify decryption and authorization. |
| B11 | [Claude setup](../../claude-subscription-directsdk/directsdk_setup.py), [admission](../../claude-subscription-directsdk/admission.py) and [login pool](../../claude-subscription-directsdk/login_pool.py) | Keep the subprocess caller identity, existing response marker and legacy credential-removal behavior. Source review confirmed that missing or failed host policy blocks child creation for explicit and ambient environments. No legacy entries are needed as credentials for the policy to work. Verify turn, discovery, setup, version and login probes. |
| B12 | [Google account auth](../../google/account_auth.py) | The known upstream client ID is retained only for refusal, and legacy credential keys remain in the removal list. Exchanges and refresh use Google's endpoint and the approved client. There is no Nous Portal lookup in Google AI Ultra. Verify mismatch, refresh and sign-out with test credentials first. |
| B13 | [Spotify authentication](../../spotify/spotify_auth.py) | Retain `HERMES_SPOTIFY_*` configuration aliases and existing login state for operator-owned Spotify registrations. The authentication and API defaults point to Spotify. Verify configured credentials and token storage. |
| B14 | [Feishu adapter](../../feishu/adapter.py) | Retain `HERMES_FEISHU_*` tuning keys for existing installations. Feishu/Lark credentials and service endpoints are vendor-specific. Verify profile scoping and configured limits. |
| B15 | [Langfuse integration](../../langfuse/__init__.py) | Retain `HERMES_LANGFUSE_*` settings, current trace labels and the default `hermes-agent` service name for existing dashboards and queries. The operator can use `OTEL_SERVICE_NAME`. Verify endpoint, tags and capture settings with test data. |
| B16 | [Teams Graph client](../../teams-pipeline/graph_client.py) | Keep the existing Graph HTTP User-Agent identity for clients and diagnostics. It sends to Microsoft Graph, with optional configured downstream sinks. Verify Graph consent and the configured destinations. |
| B17 | [Memory Wiki dashboard](../../memory-wiki/dashboard/plugin_api.py) and [core](../../memory-wiki/dashboard/memory_wiki_core.py) | Preserve paired internal module names for the dashboard and cache, along with historical topic data. Backend state and cache remain profile-local and desktop recovery now names the elnox executable. Verify cache and the disabled-backend recovery screen. |

## Coverage by plugin

Static inspection followed tracked manifests into registration, production and helper code, native and portable entry points, subprocesses, state and credential lookups, and endpoint references. The source parse covered 251 production and helper Python files. The direct host import review resolved the pinned host paths and move table. Dynamic availability, signatures in exercised branches, and service behavior still require Phase 4.

| Plugin | Audited integration and disposition |
| --- | --- |
| Accent Picker | Native desktop plugin SDK and local appearance settings. Upstream homepage is informational. |
| Advanced Delegation | Host routing and scoped ledger, elnox CLI, and skill substitutions. B04. |
| Agent Importers | Source directories, profile-safe migration, cron/restore commands and archived credentials. B05, D4. |
| Blender | Portable manifest, bundled skill and local Blender RPC service. Blender installation and bridge availability are D6. Historical verification references are C. |
| Bubblewrap | Native sandbox discovery, real homes, binds, trust anchors and subprocess paths. B07. Linux bubblewrap and site capabilities are D6. |
| Camofox | Host-resolved browser policy, local browser service and cron teardown instructions. Local Camofox runtime is D6. |
| Claude Subscription DirectSDK | Provider discovery, fail-closed credential policy, login pool and local Claude Code. B11, D5, D6. |
| ElevenLabs Music | Host profile secret and generated-audio paths, vendor API and provenance storage. ElevenLabs key/region are D6. |
| ElevenLabs Sound Effects | Vendor API, generated-audio paths, provenance storage and corrected skill template. ElevenLabs key/region are D6. |
| Feishu | Adapter, scoped configuration and Feishu/Lark endpoints. B14, D6. |
| Google | Distinct API-key and account auth paths, client grant binding and native/provider floor. B12, D2, D5. |
| Google Meet | Launcher for the active profile, worker IPC, local/remote node and operator CLI. B08, D6, D8. |
| Hermes Mobile App Connector | Device bridge, pairing URL/key scope, push payload, profile lifecycle notices and prompt detection. B09, B10, D3. |
| Hermes Security | Scoped storage, stable ID, attested skills and third-party dependency metadata tools. [A1 resolved](#hermes-security-skill-paths-a1), B06. Optional public advisory/EOL data and local helpers are D6. |
| Home Assistant | Configured Home Assistant endpoints, adapter and tool registration. Owner instance/token are D6. |
| Langfuse | Profile configuration, trace metadata, capture controls and vendor/self-hosted endpoint. B15, D6. |
| MCP Serve | Stdio config, stable identity, read-only state polling, profile session registry and channel send. B02. |
| Memory Wiki | Dashboard and desktop entry points, profile-backed read-only aggregation and local cache. B17. |
| Meshy | Scoped vendor key, portable entry and rendering helper/cache. Meshy, npm/browser and media utilities are D6. |
| QQ Bot | Host adapter/private helpers and scoped credentials. QQ bot registration and optional transcription services are D6. |
| rea | Portable manifest, local tooling and bundled skill metadata. Optional vendor/distribution tooling is D6. |
| Singularity | Apptainer discovery, owned overlay path, exact sweep, host credential/skill binds and image defaults. Read-only bind destinations come from the host under `/root/.elnox`. Existing containment flags remain. D1, D7. |
| Snyk | Portable manifest and pinned vendor MCP command. Snyk CLI/npm and account are D6. |
| Spotify | OAuth application, active profile token store and vendor services. B13, D6. |
| Teams Pipeline | Host transcription helpers, Microsoft Graph and configured Linear/Notion sinks. B16, D6. |
| TouchDesigner | Portable MCP entry, twozero download and helper's elnox config path. Desktop TouchDesigner/twozero are D6. |
| Weixin | Host adapter/private helpers, profile isolation and Weixin iLink/CDN endpoints. Platform pairing is D6. |
| X Chat | Local key/state storage, E2EE adapter, X endpoints, wake aliases and scoped-lock lifetime. B03, D6, D9. |

## Cleanup commits

| Commit | Before and after |
| --- | --- |
| `93529cac4779c37bb99d1c3d137dc4a0a9015cbb` | X Chat recognized only Hermes group wakes and could release using a rotated token prefix. The adapter now accepts the elnox wake names too, refuses polling when the lock cannot be acquired, and releases the original identity even if HTTP close fails. The operator paths and send command now match the host. |
| `3993de2a41f2b5833118d975152c517980537acb` | Singularity used the Hermes HPC namespace and a broad `hermes-*` sweep. It now derives the OS account name for an elnox HPC namespace and scopes discovery and cleanup to the elnox overlay root. The related test fixtures encode the retained Hermes directory. Bubblewrap now recognizes the host's elnox CA-bundle key. |
| `043cb948e204c7cd3c5dd20c52ba5a87a7e4f20d` | Meshy could use the Hermes home for cache and tool discovery. It now uses the elnox home and runtime store. TouchDesigner resolves the current elnox config before checking for duplicate MCP entries. Advanced Delegation, ElevenLabs Sound Effects and TouchDesigner now use the supported skill token. Delegation's ledger messages name the elnox executable. |
| `c950fda87cf2c518632883796cf0eb534ec5d07e` | OpenClaw wrote raw gateway settings into the report archive and offered to export a token as an unused legacy environment key. New archives use the existing credential redactor, and the legacy export is gone. Guidance uses elnox import, cron and WhatsApp commands. A regression fixture covers redaction with credentials opted in. |
| `05107ceff685ee80c356eec6163087c372fadeae` | Google Meet's setup and worker/node messages could direct operators to obsolete CLI commands or paths. They now name elnox. Mobile English lifecycle notifications recognize elnox restart and shutdown, and capability discovery uses the canonical approval hook module. Existing wire names are preserved. |
| `37008fd595dffea47925fcdf3fc3c3b1f1c95cdc` | TouchDesigner manual cleanup pointed to a fixed Hermes path. It now directs the operator to the active profile's config with `elnox config path`. |
| `944d7128b14135103fb087fc6ff7d88613735bd2` | The Memory Wiki desktop recovery command and Camofox cron teardown named the legacy executable. They now name elnox. Updated Memory Wiki's recovery assertions and the MCP Serve and Spotify command module descriptions. |

## Hermes Security skill paths (A1)

The elnox host matches `${ELNOX_SKILL_DIR}` and `${ELNOX_SESSION_ID}` in `agent/skill_preprocessing.py:17,36–44`. The legacy token remained literal, so the rendered instructions could not locate the bundled references by that path. The plugin-local correction changes one token per affected skill. A host alias would change the shared template vocabulary and could affect unrelated skills. The plugin-local change keeps the host's existing template setting and session substitution, the `hermes-security` identity, and the existing access rules.

Both skill view and slash-command activation use the selected skill directory supplied by the active profile's plugin registry. With template variables enabled, the seven paths expand from that directory and their existing `../../` suffix leads to the same plugin's bundled references. Static inspection confirmed the referenced files exist within the plugin. The correction adds no path lookup or permission changes.

| File | Lines |
| --- | --- |
| `hermes-security/skills/define-security-policy/SKILL.md` | 24 |
| `hermes-security/skills/fix-finding/SKILL.md` | 16 |
| `hermes-security/skills/security-audit/SKILL.md` | 20 |
| `hermes-security/skills/security-diff-review/SKILL.md` | 16 |
| `hermes-security/skills/threat-model/SKILL.md` | 20 |
| `hermes-security/skills/validate-finding/SKILL.md` | 16 |
| `hermes-security/skills/verify-fix/SKILL.md` | 16 |
| `hermes-security/ELNOX_DOWNSTREAM_SHA256.json` | 1–9 |
| `hermes-security/scripts/provenance.py` | 85–97 |
| `hermes-security/tests/plugin/test_manifest.py` | 66–73 |

The [original provenance ledger](../../hermes-security/UPSTREAM_PROVENANCE.json) still records the sources and imported destination bytes. The [downstream checksum record](../../hermes-security/ELNOX_DOWNSTREAM_SHA256.json) records the seven shipped hashes after elnox's token changes. The existing provenance checks now account for both records. The seven files each differ from the imported version by just the recorded substitution. Licenses, notices and authorship are unchanged.

In Phase 4, verify skill view and slash-command rendering with template variables enabled in two disposable elnox profiles. Confirm all seven references point to the selected plugin installation, keep the literal token when substitution is disabled, and retain the existing profile-local storage namespace. Run the existing provenance check against the pinned upstream checkout. No application or plugin code, tests, builds, linters, or type checkers ran for this correction.

## Phase 4 handoff

Prepare isolated fresh and named elnox profiles, a Git identity with access to the private source, and known host release metadata for the version-floor cases. Use approved credentials only for integrations exercised live. The owner can begin local verification with test doubles while external Google, mobile and Singularity provisioning is pending. Source parsing, Git integrity checks, diff review and file comparisons were completed. Builds, tests, linters, type checkers, applications and plugins were not run. Phase 4 has not begun.

## Per-file cleanup lines

Post-change line spans and additions/removals are against the plugin compatibility checkpoint. Tests listed here were reviewed as source.

| Path | Post-change lines | Added | Removed | Cleanup commit |
| --- | --- | ---: | ---: | --- |
| `advanced-delegation/skills/model-routing/SKILL.md` | 69, 72, 80, 86–91 | 9 | 9 | `043cb94` |
| `advanced-delegation/skills/model-routing/scripts/route_ledger.py` | 18, 58, 323 | 3 | 3 | `043cb94` |
| `agent-importers/README.md` | 73, 79–80, 115, 117, 122, 155 | 7 | 5 | `c950fda` |
| `agent-importers/cli.py` | 214, 517, 535, 549 | 4 | 4 | `c950fda` |
| `agent-importers/openclaw.py` | 377, 388, 405 | 3 | 3 | `c950fda` |
| `agent-importers/skills/openclaw-migration/scripts/openclaw_to_elnox.py` | 135, 548, 561, 2451, 2625, 2629–2630, 2632, 3093, 3095, 3120, 3313 | 12 | 16 | `c950fda` |
| `agent-importers/tests/test_openclaw_script_hardening.py` | 163–177 | 15 | 0 | `c950fda` |
| `bubblewrap/sandbox.py` | 162 | 1 | 1 | `3993de2` |
| `camofox/README.md` | 149 | 1 | 1 | `944d712` |
| `elevenlabs-sound-effects/skills/elevenlabs-sound-design/SKILL.md` | 137–141 | 5 | 5 | `043cb94` |
| `google-meet/README.md` | 30, 54, 58, 62, 65, 72–75, 82, 84, 86, 91, 94, 105, 115–116, 122–123, 134, 139 | 21 | 21 | `05107ce` |
| `google-meet/SKILL.md` | 47–50, 53, 70–71, 75–76, 79, 106, 137, 146 | 13 | 13 | `05107ce` |
| `google-meet/__init__.py` | 36, 61, 89 | 3 | 3 | `05107ce` |
| `google-meet/cli.py` | 1, 39, 43, 46, 49, 53, 67, 98, 105, 120, 128, 136, 207, 216, 237, 296 | 16 | 16 | `05107ce` |
| `google-meet/meet_bot.py` | 637 | 1 | 1 | `05107ce` |
| `google-meet/node/cli.py` | 1, 39, 95 | 3 | 3 | `05107ce` |
| `google-meet/node/protocol.py` | 7 | 1 | 1 | `05107ce` |
| `google-meet/node/registry.py` | 3 | 1 | 1 | `05107ce` |
| `google-meet/node/server.py` | 1, 4, 6 | 3 | 3 | `05107ce` |
| `google-meet/process_manager.py` | 3 | 1 | 1 | `05107ce` |
| `google-meet/tools.py` | 72, 81, 133, 166, 171 | 5 | 5 | `05107ce` |
| `hermes-mobile-app-connector/push/adapter.py` | 655, 1328 | 2 | 1 | `05107ce` |
| `mcp-serve/cli.py` | 1 | 1 | 1 | `944d712` |
| `memory-wiki/desktop/plugin.js` | 85 | 1 | 1 | `944d712` |
| `memory-wiki/tests/desktop.test.mjs` | 83, 229 | 2 | 2 | `944d712` |
| `meshy/skills/meshy-3d/SKILL.md` | 33, 239, 247 | 3 | 3 | `043cb94` |
| `meshy/skills/meshy-3d/references/blender.md` | 53 | 1 | 1 | `043cb94` |
| `meshy/skills/meshy-3d/references/messaging.md` | 3, 5, 12–13, 17, 21 | 6 | 6 | `043cb94` |
| `meshy/skills/meshy-3d/references/preview-video.md` | 28, 36, 38, 59, 77, 80, 84, 87 | 8 | 8 | `043cb94` |
| `meshy/skills/meshy-3d/scripts/render_preview.mjs` | 60–68, 70–71, 74–75, 79, 127, 134, 435 | 17 | 9 | `043cb94` |
| `singularity/README.md` | 50 | 1 | 1 | `3993de2` |
| `singularity/singularity_env.py` | after 13, 74, 90–97, 111–117, 143, 278 | 18 | 7 | `3993de2` |
| `singularity/tests/test_singularity_environment.py` | 161, 165–166, 171 | 4 | 2 | `3993de2` |
| `spotify/spotify_cli.py` | 1 | 1 | 1 | `944d712` |
| `touchdesigner/skills/touchdesigner-mcp/SKILL.md` | 67, 83–84 | 3 | 3 | `043cb94`, `37008fd` |
| `touchdesigner/skills/touchdesigner-mcp/scripts/setup.sh` | 11–13, 50, 52 | 5 | 4 | `043cb94` |
| `xchat/README.md` | 46, 48, 83, 88, 114, 130 | 6 | 6 | `93529ca` |
| `xchat/adapter.py` | 24, 85, 109–110, 223, 448, 451, 518, 528–529, 533, 535–536, 603–606, 608–610, 612–615, 1052, 1370, 1786, 1861 | 28 | 22 | `93529ca` |
| `xchat/cli.py` | 12 | 1 | 1 | `93529ca` |
