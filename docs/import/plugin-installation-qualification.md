# Plugin installation and dependency qualification

The starting plugin revision was `bc18f59b4d9c0558ec1ec70717a521e74bd61f5b`. Native installation used the read-only `elnox-lab/elnox-development` source at `3503aea2a386b0d4bd9442cf68bc10ef164a7781` on Linux x86-64. The host bootstrapped its pinned CPython 3.14.9 and uv 0.13.5 in a fresh scratch profile. Independent package checks also used Python 3.12.14 and Node 24.22.3 with npm 11.19.1. [Native host source](https://github.com/lumesky-nox/elnox-lab/tree/3503aea2a386b0d4bd9442cf68bc10ef164a7781) · [Earlier stabilization](plugin-stabilization.md)

## Clean installation

Native discovery accepted all **28 manifests**. The host cloned each pinned subdirectory from local Git, ran its normal install checks, recorded the revision and published **27 agent packages**. Its dependency manager activated those 27 together from a clean profile and a new interpreter loaded all 27 with their registrations. This includes two model-provider packages supplying three provider IDs and five portable packages. The Desktop installer published **six byte-identical Desktop payloads** from the pinned tree. Accent Picker is the one desktop-only package.

PyPI and npm were contacted for declared packages and package metadata. The installation used empty scratch homes and package caches, fresh Git clones, and the host's shipped dependency lock. Neither plugin checkout caches nor existing `node_modules` entered the installed trees. Tests used synthetic profiles and local fixtures. No real credentials or live service requests to plugin vendors were used.

| Plugin | Clean install result | Runtime or packaging scope |
| --- | --- | --- |
| Accent Picker | Desktop install and removal passed | Cold build reproduced the shipped ESM entry. |
| Advanced Delegation | Agent install, activation and removal passed | Uses native host packages and APIs. |
| Agent Importers | Agent install, activation and removal passed | Both native commands and the OpenClaw skill registered. |
| Blender | Portable install, activation and removal passed | The declaration references a pinned Blender Git artifact. Blender and that external artifact were not started or fetched. |
| Bubblewrap | Agent install, activation and removal passed | Backend registration passed. Kernel namespace qualification remains host-dependent. |
| Camofox | Agent install, activation and removal passed | Tools registered. The ordinary local Git install was refused the credential-bearing vault backend under the native catalog policy. |
| Claude Subscription DirectSDK | Agent install, activation and removal passed | Provider registered and synthetic cleanup tests passed. Claude Code executable and vendor acceptance are separate. |
| ElevenLabs Music | Agent and Desktop install and removal passed | `httpx` resolved. Cold ESM build, tests and typecheck passed. |
| ElevenLabs Sound Effects | Agent and Desktop install and removal passed | `httpx` resolved. Cold ESM build, tests and typecheck passed. |
| Mobile Connector | Agent install, activation and removal passed | `cryptography` resolved. Released formats were untouched. |
| Security | Agent and Desktop install and removal passed | Checked-in Desktop ESM passed syntax and byte checks. Targeted registration and sealed report tests passed. |
| Feishu | Agent install, activation and removal passed | Lark SDK and QR dependencies resolved. Onboarding tests passed. |
| Google | Agent install, activation and removal passed | Gemini and Google AI Ultra registered using the host dependency set. |
| Google Meet | Agent install, activation and removal passed | Exact Playwright and WebSockets pins resolved. The system Chromium offline DOM probe passed. |
| Home Assistant | Agent install, activation and removal passed | `aiohttp` resolved. Windows-only `tzdata` remains marker-gated. |
| Langfuse | Agent install, activation and removal passed | Exact SDK pin resolved. Targeted hook, client and attribution tests passed. |
| MCP Serve | Agent install, activation and removal passed | MCP 2.x `MCPServer` and `typing_extensions` resolved. |
| Memory Wiki | Agent and Desktop install and removal passed | Cold dashboard build reproduced its tracked bytes. The hand-authored Desktop ESM passed syntax and installation checks. |
| Meshy | Portable and Desktop install and removal passed | Native MCP declaration and skill registered. Cold ESM build, tests and typecheck passed. |
| QQ Bot | Agent install, activation and removal passed | Base dependencies resolved. The optional SILK dependency built with Clang and passed real local decoding through the corrected adapter. |
| REA | Portable install, activation and removal passed | Both skills and the pinned MCP declaration loaded. Vendor analysis tooling was not executed. |
| Singularity | Agent install, activation and removal passed | Native backend registered. A supported runtime and approved explicit image are needed for acceptance. |
| Snyk | Portable install, activation and removal passed | MCP declaration and skill loaded. The vendor CLI and scans were not executed. |
| Spotify | Agent install, activation and removal passed | HTTPX, cryptography and Pillow ranges coexist with the native host's pins. |
| Teams Meeting Pipeline | Agent install, activation and removal passed | Exact HTTPX pin and SOCKS extra resolved. Graph webhook binding tests passed with fixtures. |
| TouchDesigner | Portable install, activation and removal passed | The package installs under manifest ID `td`. Native loader validated the loopback MCP declaration and skill. |
| Weixin | Agent install, activation and removal passed | `aiohttp` and `cryptography` resolved. iLink service acceptance remains external. |
| X Chat | Agent install, activation and removal passed | Exact Chat XDK pin imported and the SDK-backed test ran. |

The removal checks used the native installer and remover. The test preserved the unrelated `.env` and auth sentinel, a second profile's configuration, an unrelated plugin-data file, a Desktop bundle, a terminal setting and the unrelated MCP declaration. The five Desktop halves removed cleanly when reconciled from their agent sources. Directly installing the Desktop half first exposed a different host behavior described below.

## Declared dependencies

| Focus | Versions in the activated native environment | Additional evidence |
| --- | --- | --- |
| Feishu | `lark-oapi 1.7.5`, `qrcode 7.4.2` | Cold standalone resolution chose Lark SDK 1.9.0 within its declared range. The native host retained 1.7.5. |
| QQ Bot | `aiohttp 3.14.5`, `httpx 0.28.1`, `qrcode 7.4.2` | `pilk 0.2.4` was built separately on Python 3.14.9 with signed Debian Clang 19 artifacts extracted to scratch. It failed to build on the compiler-free baseline. No dependency versions changed. |
| Google Meet | `playwright 1.64.0`, `websockets 15.0.1` | Chromium 156.0.8078.79 passed a local offline DOM probe. Android excludes both dependencies by marker. Plugin registration is limited to Linux and macOS. |
| Langfuse | `langfuse 4.15.2` | Standalone cold resolution, import and tests with the exact SDK passed. |
| Teams Pipeline | `httpx[socks] 0.28.1`, `socksio 1.0.0` | The enabled native environment contained the SOCKS backend. No proxy or Graph service was contacted. |
| X Chat | `chatxdk 0.4.1`, `httpx 0.28.1` | `chat_xdk` imported from the exact wheel and its SDK-backed adapter test passed. |

All 14 nonempty default Python dependency sets passed isolated no-cache installation and their applicable import and consistency checks. The first MCP Serve import probe used the removed SDK path `mcp.server.fastmcp`. The corrected probe imported `mcp.server.MCPServer`, which is what the plugin uses. Each of the six focus dependency sets resolved with binary wheels for CPython 3.14 on Windows x86-64 and macOS arm64. Those 12 cross-resolutions establish package availability. OS-specific runtime behavior was exercised only on Linux.

The native host selected `cryptography 50.0.2` and `mcp 2.3.0`. The Mobile manifest and its Python project repeat the same cryptography range. The installer reads the project as the authoritative declaration, and the ranges agree. Plugin imports of core-provided packages such as FastAPI, cryptography for Google OAuth, and psutil for Meet process ownership resolved in the managed host environment. No plugin dependency substitutions, manifest changes or new requirements were needed.

## Portable and Desktop distribution

| Portable package | MCP declaration | Skills |
| --- | --- | --- |
| Blender | `blender` over stdio through `uv` at the pinned Git revision | `blender` |
| Meshy | `meshy` over stdio using `@meshy-ai/meshy-mcp-server@0.6.5` | `meshy-3d` |
| REA | `rea` over stdio using `rea-agents@6.7.0` | `crash-triage`, `reverse-engineer-anything` |
| Snyk | `sn` over stdio using `snyk@1.1306.0` | `snyk-security-scan` |
| TouchDesigner | `td` over streamable HTTP on loopback port 40404 | `touchdesigner-mcp` |

The native portable loader returned no diagnostics in all five cases. Registry metadata and downloaded tarballs confirmed all three npm references. Vendor CLI lifecycles, post-install scripts and MCP sessions were outside this check.

The source builds supplied by Accent Picker, both ElevenLabs plugins, Memory Wiki and Meshy ran from fresh Git archives and fresh npm caches. The four generated Desktop entries and Memory Wiki's generated dashboard bundle matched the tracked bytes. Accent Picker used its exact esbuild 0.28.1 declaration via `npm install`. The other four projects used `npm ci`. Memory Wiki and Security ship hand-authored Desktop entry modules. Both matched the installed bytes and passed ESM syntax checks. Security provides no build step. A release Desktop SDK and interactive UI run was outside this qualification.

## Focused review and regressions

- **Claude DirectSDK.** Injecting a descriptor close error in the fast-return drainer reproduced a stranded concurrency slot and an unhandled thread exception. The cleanup now tolerates an OS close error, closes the other descriptors, removes the process from the drain set and releases the slot. The existing first-result timing test now measures from native child spawn so cold host discovery no longer enters the transport timing budget. It still asserts that the result returns while the child is alive and that the grace reaper closes the relay and process.
- **QQ Bot.** The real `pilk` probe reproduced a failure on a valid `.silk` input. The old retry copied the input over itself and then deleted it. Its high-level dependency helper also left decoded PCM in system temp. The adapter now decodes directly into private scratch, preserves the input through conversion, and gives WAV input and output distinct private paths. It also drains FFmpeg stderr and kills and reaps the child on timeout or cancellation. The regressions cover native and mislabelled SILK inputs, PCM cleanup, source and output isolation, and cancellation. A separate real FFmpeg probe converted locally synthesized WAV through the same adapter.
- **Registration and security.** The activation pass exercised the seven direct registrations from the stabilization change against the pinned host. The review checked request ownership around cancellation and process handoff, Singularity's owner checks, native platform flags, and Camofox's unchanged provenance admission. Synthetic Feishu, QQ Bot and X Chat tests exercised configuration or credential handling. Security registration and sealed bundle integrity tests passed. No released protocol or report format was changed.

| Regression group | Final result |
| --- | --- |
| Claude fast return, lifecycle, probe lifecycle and client close | **41 passed** on managed Python 3.14.9. An independent run on 3.12.14 also passed 41. |
| QQ Bot full suite | **140 passed**, with two existing warnings from mocked WebSocket coroutines. |
| Feishu onboarding | **10 passed**, with one SDK deprecation warning. |
| Google Meet | **75 passed.** |
| Langfuse plugin | **127 passed.** |
| Teams Pipeline | **50 passed.** |
| X Chat | **89 passed**, including the case previously skipped without the SDK. |
| Security report and registration | **19 passed.** |
| Node suites and configured checks | **127 passed.** All configured type and syntax checks passed. |

The final selection contains **551 Python passes**, **127 Node passes**, and zero test failures or skips. The failed baseline probes and repeated runs are excluded. Whitespace and Ruff's unused-import and undefined-name checks passed on the changed files.

## Integration boundaries

- **Plugin code.** No unresolved plugin defect was reproduced after the fixes in the qualified paths. The supported install workflow is ready for native integration.
- **Host package metadata.** Plain `uv pip check` reports that `browser-harness 0.1.13` requires Pillow 12.3.0 while the host selects 13.0.0. The same warning appeared in a separately bootstrapped host-only profile without plugins. The host declares the override in its source lock policy, and native PM accepted it in both installs. The plugin requirements did not introduce the mismatch.
- **Host Desktop removal.** A directly installed paired Desktop half records its own destination as its source. Uninstalling that agent package leaves the Desktop copy behind. Ordinary Desktop removal refuses paired halves, and reconcile sees the self-referential source as present. The explicit host removal operation cleaned the five copies in the synthetic profile. Independently installing the agent packages first and materializing their Desktop halves gave all five a real agent source, and ordinary agent removal plus reconcile then removed all five. The host code owns this distinction.
- **Trust and release.** Camofox vault fill still needs a verified or official catalog record. The pinned native development checkout was unstamped. Release qualification needs the intended stamped host and Desktop build, the authorized distribution and catalog path, real container and namespace tests, and vendor acceptance with approved accounts and credentials. No live services, real accounts, foreign OS runtimes, or hardware-dependent paths were qualified here.

## Reproduction and scope

- Use a scratch `HOME`, `ELNOX_HOME`, runtime directory and cache with the pinned host source. Run the native `cmd_install` on each `file://…#subdirectory` at the requested SHA. Activate the installed set with the native PM selection transaction. In the selected interpreter, run `PluginManager.discover_and_load()` and model-provider discovery. Use the native Desktop installer, remover and reconcile paths in the same synthetic profile.
- Use `uv venv`, `uv pip install --no-cache -r declared.txt` and `uv pip check` for each nonempty declaration. For the wheel checks, use `uv pip compile --python "$python314" --python-platform "$target" --only-binary=:all: --no-cache`. For the npm artifacts use `npm ci` or the pinned Accent Picker install, `npm run build`, byte comparison, the package's configured tests and `npm pack --ignore-scripts` for portable npm declarations.
- Verification changes are in `claude-subscription-directsdk/directsdk.py`, `claude-subscription-directsdk/tests/test_directsdk_fast_return.py`, `qqbot/adapter.py`, `qqbot/tests/test_qqbot.py`, `qqbot/README.md`, and this report.

**READY FOR PLUGIN INTEGRATION** on the pinned native host. Full release acceptance still depends on the host, trusted catalog, platform and service checks above.
