# Official plugin stabilization

The work started at `cd181348ae821075ae3dcacfa504aaea86dbb6e6` on `cleanup/native-elnox-identity`. Runtime checks used the read-only `elnox-lab/elnox-development` checkout at `3503aea2a386b0d4bd9442cf68bc10ef164a7781`. This report supersedes the test outcomes and open plugin issues in the two preceding audits. Those reports record the earlier revisions, decisions and historical evidence. [Native host](https://github.com/lumesky-nox/elnox-lab/tree/3503aea2a386b0d4bd9442cf68bc10ef164a7781) · [Identity audit](native-identity-audit.md) · [Compatibility cleanup](legacy-compatibility-cleanup.md)

## Corrections and evidence

- **Claude DirectSDK.** A stack trace on the starting revision showed a cancelled request leaving request-body preparation, entering child environment filtering, and waiting inside native platform discovery. The worker outlived the test's join and could still own a request at teardown. The request now checks cancellation before and between preparation stages, on first stream consumption, and after admission to the concurrency pool. The spawn check remains serialized with process ownership. Cancellation snapshots the relay before aborting it so a concurrent detach cannot invalidate the reference between the check and the call. The sync and async regression cases check that cancelled preparation reaches neither credential filtering, the usage probe, nor relay startup. The deferred-stream case checks that a cancelled stream cannot prepare child credentials. The lifecycle suite also exercised the existing group reaping and request-scoped cleanup tests with synthetic children.
- **Direct registration.** Agent Importers, Camofox, Google Meet, Home Assistant, Langfuse, Singularity and Teams Pipeline searched for implementations that shipped in the original application and could suppress their own registration. The pinned native host has none of those implementations. The plugins now register the CLI, tools, platforms, hooks and backends they own through the native APIs. Agent Importers keeps both commands and its OpenClaw skill. Home Assistant passes the native target parser, trusted inbound flag, display tier and shared environment prefixes directly. Older-host fixtures and inert-branch tests were removed. Native registration checks cover the remaining behavior.
- **Singularity.** With no configured image, the provider refuses environment creation before disk checks or runtime startup. Per-task override, profile config precedence, environment selection and local SIF handling passed. The original 15 failures were caused by the container mapping the owner of `/` to UID 65534. The fake-runtime test fixture models a root-owned `/` while exercising real filesystem checks beneath it. A shared writable parent still fails. No runtime or default image was added.
- **Bubblewrap.** The runtime-directory test constructs the same mount list on a headless host by modeling the directory and its keyring child. The mask assertions still check the generated sandbox layout. The namespace probe separately records the kernel limitation.
- **Google.** All 12 tests passed with the unmodified production store and assertions. Both previously blocked cases used an ordinary private writable directory in `/dev/shm` with no ancestral Git marker. The checkout-shaped temporary roots had read-only Git markers and correctly triggered the store's repository guard. The suite exercised provider discovery, account record isolation, expired grants, explicit client configuration and profile-bound keychain references using synthetic inputs.
- **Mobile and Security.** The local native dashboard accepted the released Mobile URL and device header, routed a result to the correct profile, and scheduled the deferred reply. The released AES-GCM associated data decrypted the fixture and the elnox-prefixed variant failed authentication. Security passed deterministic report finalization, schema, seal and tamper tests, desktop registration and workbench tests, deployment sealing and profile isolation. Released identifiers and stored evidence remain intact.

## Results by plugin

The native host discovered **28 manifests**. The collection registered **27 agent packages**, including five portable packages with skills and MCP declarations and two model-provider packages with three provider IDs. The desktop installer materialized **six desktop halves**. Accent Picker is desktop-only. The scratch native registry was unloaded after the check. The reference checkout is unstamped and reports an unknown release version. These runs establish integration with its source revision. Release admission against a stamped application remains a separate check.

| Plugin | Registration, configuration and isolated validation | Remaining dependency or scope |
| --- | --- | --- |
| Accent Picker | Desktop entry materialized. The pinned esbuild build reproduced the checked-in bundle. | Interactive theme and preference behavior in the release Desktop app. |
| Advanced Delegation | CLI, slash commands, routing store, profile and dashboard tests. **397 passed, 4 skipped.** | The native reference lacks the public config transaction and immediate global backend switching exercised by four optional cases. |
| Agent Importers | Native CLI and skill, import preview, config and sync manifests. **149 passed, 1 skipped.** | Windows PowerShell and task-list path. |
| Blender | Native portable loader registered the Blender MCP declaration and skill. | Vendor bridge and a running Blender instance. |
| Bubblewrap | Native terminal backend, arguments, credential masks, host and scratch configuration, path and permission checks. **466 passed, 159 skipped.** | 158 require working namespace setup and one checks off-Linux behavior. Kernel-backed boundaries need a supported host. |
| Camofox | Native tool, CLI and lifecycle registration, loopback REST server, session persistence and cleanup. **148 passed.** | Real Camofox server and trusted catalog provenance for vault fill. |
| Claude Subscription DirectSDK | Native provider, synthetic CLI and relay, request ownership, auth filtering, process lifetime and working-directory isolation. **862 passed, 1 skipped, 9 subtests passed.** | Windows process launch flags and live Claude Code, subscription and model qualification. |
| ElevenLabs Music | Native tools and Desktop entry, HTTP fixtures and parsing. **33 Python and 5 Node passed.** Build and typecheck passed. | Vendor requests and Desktop use. |
| ElevenLabs Sound Effects | Native tools and Desktop entry, HTTP fixtures, local sound library. **51 Python and 18 Node passed.** Build and typecheck passed. | Vendor requests and Desktop playback. |
| Mobile Connector | Native hooks, dashboard and profile stores, pairing, crypto, delivery retry, notification lifecycle, leases and cleanup. **492 passed, 3 skipped, 535 subtests passed.** Released HTTP route and AAD checks also passed. | Three host-capability or revision-specific cases. Real iOS, Android and relay delivery. |
| Security | Native CLI, hooks, tools, Desktop registration, schema and sealed evidence. **626 passed.** | The run covers plugin and unit tests plus deployment sealing and profile isolation integration. Broader scanning, validation, benchmark and live evaluation suites were outside this offline evidence check. |
| Feishu | Native platform, configuration, callback authorization and synthetic gateway traffic. **353 passed.** | Live Feishu/Lark enrollment and the declared QR dependency during release installation. |
| Google | Native Gemini and Google AI Ultra providers, file-store round trip, credential and profile isolation, and explicit OAuth configuration. **12 passed.** | Google AI Ultra approval for the exact OAuth client and a real OS keychain. |
| Google Meet | Native tools and CLI, local process/profile ownership, caption and finalize tests. **75 passed.** | Declared Playwright pin, headless browser, audio and a real Meet session. |
| Home Assistant | Native platform fields and four tools, scoped auth, local adapter and gateway tests. **369 passed, 1 skipped.** | macOS Local Network Privacy and a live Home Assistant instance. |
| Langfuse | Native tracing hooks, configuration, redaction, attribution and fake client lifecycle. **193 passed.** | Declared SDK pin and real collector. |
| MCP Serve | Native CLI, stdio bridge, tool inventory and approval/profile integration. **131 passed.** | External MCP clients and configured gateways. |
| Memory Wiki | Native dashboard package and Desktop entry, DB aggregation, local dashboards. **121 Python and 33 Node passed.** Build and syntax checks passed. | Release Desktop and dashboard use with persisted data. |
| Meshy | Native portable MCP and skill discovery, Desktop entry, previews and tools with fake API responses. **136 Python and 71 Node passed.** Build and typecheck passed. | Live Meshy API, real assets and Desktop use. |
| QQ Bot | Native platform and configuration, mock credential and gateway traffic, transport cleanup. **137 passed.** | Tencent onboarding, live gateway and declared QR dependency during release installation. |
| REA | Native portable loader registered the REA MCP declaration and two skills. | Vendor server setup and execution. |
| Singularity | Native terminal provider and explicit image selection, simulated instance start/exec/stop, resource flags, overlays, cache and scoped registry credentials. **34 passed.** | Apptainer or Singularity, supported host ownership and namespace settings, and a qualified image. |
| Snyk | Native portable loader registered the Snyk MCP declaration and skill. | Vendor CLI and authorized service account. |
| Spotify | Native CLI, tool and slash registration, local OAuth and HTTP fixtures. **151 passed.** | Spotify account, approved app and playback. |
| Teams Meeting Pipeline | Native CLI, Graph webhook binding, isolated job store and summary pipeline. **50 passed.** | SOCKS extra if used, Microsoft Graph, transcription and configured delivery sinks. |
| TouchDesigner | Native portable loader registered the twozero MCP declaration and skill. | Running vendor bridge and TouchDesigner. |
| Weixin | Native platform registration, fake iLink traffic, routing and cleanup. **115 passed, 3 skipped.** | Native host lacks the per-attachment voice indicator. Live Tencent account and service. |
| X Chat | Native platform, credential and scoped lock handling, reconnect and routing. **88 passed, 1 skipped.** | Declared Chat XDK pin and a real vendor connection. |

### Test runs

- **Python** recorded **5,189 passed, 173 skipped, 544 passing subtests and zero unresolved failures** in the selected final matrix. Repeat runs and intentional baseline failures are excluded. The full Claude run recorded 861 passes and two skips. Re-running its working-directory case outside the marked roots added a pass and left the Windows-only skip. The first Meshy pass used the system-only PATH and skipped four Node-backed cases. With Node added to PATH, all 136 passed.
- **Node** recorded **127 passed and zero failures**. The cache supplied lockfile dependencies for ElevenLabs Music, ElevenLabs Sound Effects, Memory Wiki and Meshy. Accent Picker has a pinned esbuild version and no npm lockfile. The initial offline npm resolution lacked a package manifest cache entry. Using the locally available identical esbuild 0.28.1 binary produced an exact bundle match. Builds also reproduced the tracked ElevenLabs, Meshy and Memory Wiki dashboard bundles.
- **Baseline comparisons** reproduced the Claude cancellation failure and the 15 ownership-blocked Singularity cases. The first registry probe used the wrong test-side hook attribute and the second reused a desktop staging directory. Fresh staging and the host's actual `hooks_registered` attribute cleared both harness errors. The full registry probe then succeeded.

### Reproduction commands

Run Python commands from each plugin directory with a separate scratch home, profile, temp directory and pytest base. Use the pinned elnox source in `ELNOX_AGENT_REPO` and `PYTHONPATH`. This run put a scratch `sitecustomize.py` first on `PYTHONPATH` to allow only loopback or local UNIX sockets through Python's connect and resolver APIs. The process environment started empty. All credentials, native subprocess tests and vendor fixture traffic were synthetic.

| Check | Command or entry point |
| --- | --- |
| Python suites | `python -m pytest -q -ra --tb=short --basetemp="$test_base" tests` for each plugin with a suite, with Security scoped as below. |
| Claude regression | The baseline selected `tests/test_lifecycle_regressions.py::test_preparation_cancel_never_spawns[False-request_body]`. The correction passed all 25 tests in `tests/test_lifecycle_regressions.py`, then the full suite. The marker-free rerun selected `tests/test_directsdk_workspace.py::test_native_runs_in_the_profiles_own_folder_with_no_parent_repo`. |
| Google and Claude marker-free temp | Use a private directory from `mktemp -d /dev/shm/elnox-audit.XXXXXXXX` for the pytest base. The Google suite is `tests`. |
| Security | `python -m pytest -q -ra --tb=short tests/plugin tests/unit` and the same pytest options for `tests/integration/test_deployment_sealing.py tests/integration/test_profile_isolation.py`. |
| Mobile released contract | Run `tests/test_elnox_profiles.py`'s driver with the released prefix while keeping the native installed directory. Use `tests/test_push_privacy.py`'s fixture for the positive and changed-AAD authentication checks. |
| Bubblewrap namespace control | `bwrap --unshare-user --ro-bind / / -- /usr/bin/true` returned `setting up uid map: Read-only file system`. |
| Node dependency and build checks | `npm ci --offline --ignore-scripts --no-audit --no-fund` in scratch worktrees with lockfiles. `npm run build` in Accent Picker, both ElevenLabs packages, Memory Wiki and Meshy. |
| Node tests and configured checks | `npm run test` for both ElevenLabs packages and Memory Wiki, `npm run test:gallery` for Meshy, `npm run typecheck` for both ElevenLabs packages and Meshy, and `npm run check` for Memory Wiki. |
| Host registration | Use `elnox_cli.plugins_discovery.scan_directory` against the staged tree, `PluginManager.discover_and_load()` in an isolated in-process profile, `providers.list_providers()`, `load_agent_plugin()` for the five portable packages, and `materialize_desktop_half()` for the six Desktop entries. Then unload the manager. |
| Static checks | Use `git ls-files` and Python `ast.parse` plus `compile` for 699 tracked Python sources. Match absolute host imports to the pinned source tree. The two Security scripts that import `evals.harness` prepend their own plugin directory and resolve its local module, as confirmed by running both scripts with `--help`. `ruff check --select F401,F821,F822,F823` passed on changed Python files. `git diff --check` passed. |
| Legacy scan | Inspect tracked filenames and `git grep -I -in -e hermes -e nousresearch` output for native config keys, runtime imports, manifests, protocol data, integration parameters and attribution. |

## Remaining contracts and blockers

- **Records and released contracts.** The scan found zero legacy-named tracked paths and zero Hermes application imports. Remaining identifiers cover Mobile wire bytes, Security sealed schemas and report metadata, deterministic Camofox storage IDs, profile-bound Google keychain references, Feishu stale-card rejection, manual pre-cutover state migration, vendor onboarding source tags, negative credential and filesystem rules, and legal or historical records. Google Meet recognizes the exact old bot argv in an already-recorded process for cleanup. Its launch uses the native plugin path. No old Google pilot provider or sign-out pool remains. [Contract disposition](legacy-compatibility-cleanup.md)
- **Plugin-side validation.** Every selected offline suite passed. The integration profile reported missing declared distributions or extras for Feishu and QQ Bot (`qrcode>=7.4.2,<8`), Google Meet (`playwright==1.64.0`), Langfuse (`langfuse==4.15.2`), Teams Pipeline (`httpx[socks]==0.28.1`) and X Chat (`chatxdk==0.4.1`). These pins and extras remain declared. Registration and fixture tests do not qualify a fresh install with those dependency versions.
- **Host-side blockers.** The host default branch at `b1ce75c4ff938ea3667f351e22728c381bcb5367` still exposes the Hermes layout. The native source used here is on `elnox-development`. The reference host lacks the optional capabilities identified in the matrix. Its provenance policy refused Camofox vault fill in the explicit local-install test while admitting the other Camofox tools. A private verified or official catalog entry is needed for vault fill with the released host policy.
- **Release-only blockers.** Qualify the stamped native host and Desktop, the private installation and dependency path, Linux namespaces, and a site-approved Singularity runtime and image. Live device entitlement and push delivery, the approved Google OAuth client, the actual Claude CLI and other vendor accounts remain unverified. This run used no real credentials and made no live vendor requests.

## Exact changed files

All entries below are modifications except this new report. Source changes are confined to this repository.

| Area | Files |
| --- | --- |
| Collection | `README.md`, `docs/import/plugin-stabilization.md` |
| Agent Importers | `agent-importers/README.md`, `agent-importers/__init__.py`, `agent-importers/tests/test_registration.py` |
| Bubblewrap | `bubblewrap/tests/test_bubblewrap_environment.py` |
| Camofox | `camofox/README.md`, `camofox/__init__.py`, `camofox/tests/conftest.py`, `camofox/tests/test_plugin_registration.py` |
| Claude DirectSDK | `claude-subscription-directsdk/README.md`, `claude-subscription-directsdk/conftest.py`, `claude-subscription-directsdk/directsdk.py`, `claude-subscription-directsdk/tests/test_lifecycle_regressions.py` |
| Google Meet | `google-meet/__init__.py`, `google-meet/tests/test_google_meet_plugin.py` |
| Home Assistant | `homeassistant/__init__.py`, `homeassistant/tests/test_plugin_registration.py` |
| Langfuse | `langfuse/__init__.py`, `langfuse/tests/test_langfuse_plugin.py` |
| Singularity | `singularity/README.md`, `singularity/__init__.py`, `singularity/plugin.yaml`, `singularity/tests/test_provider.py`, `singularity/tests/test_registry.py`, `singularity/tests/test_singularity_environment.py` |
| Teams Pipeline | `teams-pipeline/__init__.py`, `teams-pipeline/tests/test_teams_pipeline_runtime_wiring.py` |
| Weixin | `weixin/__init__.py` |

**Plugin code passed offline stabilization and is ready for integration review on the native host. NOT READY TO MERGE into a release branch.** The host, catalog and external acceptance checks above remain open.
