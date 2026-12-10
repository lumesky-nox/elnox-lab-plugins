# Native elnox plugin audit

## Repository state

The cleanup branch is **cleanup/native-elnox-identity**. It starts at the clean, fetched plugin main commit **cc370c4cc957cc925a721628c9ce77c56e3e8242**. The original pinned import is **b56abee1d6814d2425a3fff61abf29fbed16c160**. The review compared that import, the later compatibility changes, and the native identity changes in **7e1d52e** and **ffb816a**. The baseline and import records remain available in Git. [Exact changed files](https://github.com/lumesky-nox/elnox-lab-plugins/compare/cc370c4cc957cc925a721628c9ce77c56e3e8242...cleanup/native-elnox-identity)

The reference host was **elnox-lab/elnox-development at 3503aea2a386b0d4bd9442cf68bc10ef164a7781**. The host repository's default main at **b1ce75c4ff938ea3667f351e22728c381bcb5367** exposes the Hermes CLI and module layout. The native development branch provides the elnox CLI, the directory loader, the provider registry, profile helpers, hook dispatch, plugin state, and the dashboard SDK. The host checkout was read-only for this audit. [Native host revision](https://github.com/lumesky-nox/elnox-lab/tree/3503aea2a386b0d4bd9442cf68bc10ef164a7781)

## Findings and changes

- **28 plugin directories** inspected and **28 manifests** discovered by the actual native loader. The 1,099-file baseline included one Hermes-named test path. The cleanup leaves zero tracked Hermes- or Nous-named paths.
- The broad initial search found **2,108 matching lines across 331 files** and **350 distinct case-folded search tokens**. The source-tree verification after code cleanup yielded **1,592 matching lines across 240 files** and **154 distinct tokens**, before this report. The tokens include upstream URLs, historical paths, and protocol identifiers. **168 distinct token spellings** in the diff have a corresponding native elnox spelling, with the standalone product name counted separately from that metric.
- **12 obsolete components found and removed**, grouped by execution path. Mobile accounted for five: the old approval observer, the policy-gate tool-start fallback, the prompt-module availability probe, the conditional relay registry field, and the old continuation-name branch. The three bundled-platform probes were in Feishu, QQ Bot, and Weixin. MCP Serve and Teams each retried an identical import in a branch left from earlier versions. Google had two remaining groups: unused OAuth broker adapters and the retired OAuth pilot's aliases and status lookup.
- **Zero alternative first-party runtime implementations** were retained. Seven compatibility surfaces remain for external contracts or existing data, as listed below. The mobile connector registers directly with the host. Its app-session and general human-input hooks cover different surfaces of the same runtime. Existing native fallbacks for optional elnox capabilities, such as per-session viewer data when gateway-wide presence is unavailable, still operate inside elnox.
- The Security writer, readers, validators, and test fixtures now agree on the existing sealed format. The manifest, CLI, package, desktop UI, and skill metadata identify the plugin as elnox. The downstream integrity ledger reflects changed bytes and the upstream attestation is preserved.
- Installation instructions now point to the elnox repository. The host's catalog filters the original upstream official collection and has no pinned entry pointing at this private collection. The collection retains all 28 plugin directories and their artwork. The supported installation path inspected was explicit Git-directory installation with a reviewed ref.

## Per-plugin review

| Plugin | Native entry points, configuration and service boundary | Validation |
| --- | --- | --- |
| Accent Picker | Portable manifest, desktop SDK, theme preference and prebuilt entry | Desktop bundle built |
| Advanced Delegation | CLI and slash registration, routing store, profile resolution and dashboard | 397 passed, 4 skipped |
| Agent Importers | CLI, OpenClaw migration script, profile and cron APIs, Grok and OpenBot import files | 151 passed, 1 skipped |
| Blender | Portable MCP declaration, local Blender Lab bridge and skill | Native manifest and MCP configuration checked |
| Bubblewrap | Terminal provider, active profile home, host-side binding policy and local Bubblewrap executable | 465 passed, 160 skipped |
| Camofox | Native browser tool registrations, scoped browser sessions and the external Camofox server | 149 passed |
| Claude Subscription DirectSDK | Native provider discovery, Claude Code subprocess, host credential filtering, relay and fake CLI | 859 passed, 2 skipped, and 1 baseline failure across the main run and targeted reruns. The full command exceeded its 240-second limit |
| ElevenLabs Music | Tool registration, desktop SDK, audio URL and ElevenLabs API | 33 Python and 5 Node tests passed. Bundle built |
| ElevenLabs Sound Effects | Tool registration, desktop SDK, audio URL and ElevenLabs API | 51 Python and 18 Node tests passed. Bundle built |
| elnox Mobile App Connector | Direct platform and hook registration, profile storage, dashboard, cron continuation, self-hosted relay, APNs and FCM client contracts | 492 passed, 3 skipped, with 535 passing subtests. The suite exercised native turn hooks and a real local gateway |
| elnox Security | CLI, tools and skill discovery, desktop route, state namespace and sealed on-disk schema | 623 plugin and unit tests passed. A 52-test contract rerun passed |
| Feishu | Direct platform, document and drive registration, scoped profile configuration and Lark SDK | 348 passed |
| Google | Native Gemini API-key and Google AI Ultra providers, explicit approved Google OAuth client and profile credential store | 8 passed. Two file-store tests blocked by the workspace's Git markers |
| Google Meet | CLI, meeting configuration, worker IPC, browser caption injection and optional audio tooling | 76 passed |
| Home Assistant | Gateway platform, device/event tools, scoped configuration and external Home Assistant API | 372 passed, 2 skipped |
| Langfuse | Host lifecycle hooks, trace metadata, scoped key resolution and external Langfuse endpoint | 194 passed |
| MCP Serve | MCP server, tool and messaging bridge, native outbound sender and session storage | 131 passed |
| Memory Wiki | Desktop registration, dashboard discovery and token, session/profile data and build | 121 Python and 33 Node tests passed. Bundle built |
| Meshy | Portable MCP server settings, desktop SDK, viewer and file handoff, external Meshy API | 132 Python passed, 4 skipped. 71 Node passed. Type check and bundle passed |
| QQ Bot | Direct gateway registration, QR onboarding, standalone send and Tencent API | 137 passed |
| REA | Portable MCP registration, REA server and local tool setup | Native manifest and MCP configuration checked |
| Singularity | Native terminal provider and explicit SIF or OCI image, scoped cache and credentials | 21 passed. Fifteen scratch-dependent cases blocked by the workspace's ownership layout |
| Snyk | Portable MCP registration, skill metadata and vendor CLI | Native manifest and MCP configuration checked |
| Spotify | Native CLI and tool registration, local OAuth flow and Spotify API | 151 passed |
| Teams Meeting Pipeline | Native CLI and transcription import, external Microsoft Graph and configured sinks | 52 passed |
| TouchDesigner | Portable MCP registration and local twozero bridge | Native manifest and MCP configuration checked |
| Weixin | Direct platform registration, native standalone sender and Tencent iLink credentials | 115 passed, 3 skipped |
| X Chat | Native gateway registration, scoped account lock, routing and X Chat XDK | 88 passed, 1 skipped |

## Remaining exact-name contracts

| Surface | Remaining spellings and reason |
| --- | --- |
| Released mobile wire format | The push adapter and privacy code, dashboard device API, OpenAPI spec, and wire-vector tests retain the **hermes** envelope, **hermes-preview-v1:** authenticated encryption prefix, **hermes-mobile-ios**, **hermes-mobile-android**, and **X-Hermes-Mobile-Device-Token**. The host itself translates the older connector URL before routing to the canonical plugin. Existing mobile clients and the relay consume those exact bytes. |
| Security's sealed format | **hermes-security.*** document types, schema IDs, **hermes-security/v1**, **hermes-security/method-1**, **hermes-security/capabilities-1**, **hermesSecurity/v1**, and the original producer field remain in serializers, validators, schema files, contract examples, evaluation inputs, and fixtures. These strings identify versioned formats, stable fingerprints, and seals. |
| Existing Feishu cards | **hermes_action**, **hermes_update_prompt_action**, **hermes_clarify_action**, and **hermes_choice_picker_action** remain in sender and callback code and corresponding tests. Already-delivered card buttons submit those fields. |
| Existing Camofox profiles | **hermes_** and **hermes_ag_** prefixes remain in the stable external browser profile identifiers and their tests. Renaming the IDs would select different browser profiles and lose access to the existing session. |
| Existing Google AI Ultra keychain records | **hermes-agent.google-ai-ultra** is honored for a previously saved reference only when its account tag belongs to the active elnox profile. New records use the elnox service and grants must match the configured OAuth client. |
| Existing Google pilot credential removal | The old pool ID is referenced by sign-out cleanup so an explicit sign-out can also clear obsolete local entries. No plugin provider alias or OAuth lookup uses it for sign-in. |
| Offline elnox state migration | **docs/import/migrate-native-state.py** names the former Security and Mobile store directories and rejects stock Hermes roots. It is a manually invoked file copy for pre-cutover elnox data. Native plugin loading reads canonical paths directly. |

Other remaining occurrences fall into these uses.

- **Vendor onboarding**. Tencent's QQ QR link includes **source=hermes**. The Feishu QR registration link includes **from=hermes&tp=hermes**. The strings are query parameters at the vendor boundary. Neither vendor request invokes a Hermes service.
- **Deny rules**. Bubblewrap masks a stock **.hermes** home. Claude drops **HERMES_** and **_HERMES_** variables before spawning its child. Google's three **HERMES_GOOGLE_*** names are registered for redaction or secret filtering. Negative tests use these names to check isolation. These settings never supply plugin configuration or runtime credentials.
- **Attribution and archival evidence**. The import inventory and ledger retain original paths, catalog entries, and hashes. License and notice files retain original copyright and authors. The Security provenance files retain the upstream repository, original source and destination hashes, and historical path keys. Plugin authors, upstream issue links, source comments, inherited release notes, archived Blender verification, upstream documentation pointers, and recorded evaluation output refer to the original product where relevant. REA names its vendor's optional Hermes setup target to tell elnox operators to avoid it.
- **Host-only boundaries**. The native host still accepts older external manifest fields, portable extension namespaces, and shipped updater input. The native host also retains older Desktop OS identities and catalog history. First-party plugin manifests and installers use the elnox forms. This repository has no tracked Hermes runtime import, legacy home setting, or first-party Hermes manifest field. [Earlier retained contracts](native-identity-migration.md#retained-reference-audit)

## Validation and open issues

The checks used Git's tracked-file and binary-text scans, Python AST parsing and compilation for 699 sources, native discovery and manifest parsing for all 28 directories, native loading of five portable packages with their MCP declarations and skills, inspection of generated Desktop bundles, and Ruff's undefined-name checks on changed Python files. Ruff found only Feishu SDK bindings also reported on the baseline. Those symbols are populated by the existing lazy SDK loader, and the Feishu suite passed with its SDK installed.

Python suites ran from each plugin with **python -m pytest -q --tb=short** and the native host on **PYTHONPATH**. Across the recorded runs, 5,166 Python tests and 127 Node tests passed. Python recorded 180 skips, 17 workspace-blocked cases and one reproducible baseline failure. The Security run selected plugin and unit tests. Its wider integration and live evaluation suites were outside this run. The JS checks used **npm ci --ignore-scripts --no-audit --no-fund**, **npm run build**, **node --test**, Memory Wiki's **test:desktop** and **test:dashboard**, and Meshy's **test:gallery** and **typecheck**. Integration runs used isolated profiles, fake credentials and local stand-ins. The test harness blocked outbound Python sockets except loopback. No live provider, registry, marketplace publication, or vendor-authentication test was performed.

| Severity | Affected paths and evidence | Minimal next verification or correction |
| --- | --- | --- |
| High | **elnox-lab/pyproject.toml** and the host package layout on default main still define Hermes entry points. Its **elnox-development** branch defines the verified elnox contract. | Use the verified native revision for packaging and tests. Align the default or release branch in the host repository. |
| High | **singularity/__init__.py**, **singularity/singularity_env.py**, and **singularity/README.md** require an explicitly configured image. No qualified elnox-owned SIF or OCI digest was available. The native host still lists a Nous image for separate Docker, Modal, and Daytona defaults. | Provision and qualify the selected image and run the existing smoke procedure with Apptainer or Singularity. Review the separate host defaults in the host repository. |
| Medium | **singularity/tests/test_singularity_environment.py** rejected scratch ancestry because the cloud root is owned by UID 65534. The same ownership assertion failed on the baseline. **bubblewrap/tests/** skipped 160 cases requiring unavailable platform or namespace capabilities. | Re-run on a normal Linux host with user namespaces and supported ownership. |
| Medium | **google/tests/test_google_plugin.py** file-store tests refuse paths under the cloud's read-only **.git** markers in both writable roots. **google/account_auth.py** requires an operator-approved Google OAuth client for Ultra. | Run file-store tests outside a marked repository and qualify direct OAuth with the approved client. |
| Medium | **claude-subscription-directsdk/tests/test_lifecycle_regressions.py** reproduces the baseline cancellation timeout in **test_preparation_cancel_never_spawns[False-request_body]**. The isolated rerun reported 23 passing cases and the same failure on both revisions. | Diagnose request preparation and worker teardown against the pinned host. The failure is separate from provider identity, discovery and credential filtering. |
| Medium | No native private catalog publication entry was present in **elnox-lab/plugin-catalog/**. Native parsing verified explicit package identities, while no marketplace publish or private installation test was performed. | Verify pinned authorized installation against the intended marketplace before publication. |
| Medium | **claude-subscription-directsdk/** used a fake CLI. **elnox-mobile-app-connector/** client, relay encryption and APNs/FCM behavior was tested with local fixtures. | Qualify the live Claude Code and mobile relay paths with approved resources. |
| Medium | Desktop checks ran against SDK shims and built bundles. Native browser, container, credential and vendor flows require the relevant external installations and accounts. | Exercise the service-specific acceptance tests on those installations. |

## Verdict

**CONDITIONAL PASS** for the plugin-repository migration. Native elnox discovery and the exercised registration, configuration, storage, relay and report paths passed their focused checks. The host default branch, full native runtime qualification, and listed environment-dependent tests remain open.
