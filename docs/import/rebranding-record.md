# Plugin import and rebranding record

This record describes the import snapshot. For subsequent fixes and current Phase 4 requirements, see [compatibility engineering](compatibility-record.md) the [final dependency audit](final-dependency-audit.md), and the [native identity migration](native-identity-migration.md).

## Revisions and inventory

- Source snapshot: `NousResearch/hermes-official-plugins@006253fa6fd766b05461b44b28aa613111be701b`
- Destination: `lumesky-nox/elnox-lab-plugins`, branch `main`
- Application reference: `lumesky-nox/elnox-lab`, branch `elnox-development`, commit `ce9d6d62c382b4db636e78a97170c9e8e352b1be`
- Import commit: `b56abee`. The parent is the destination's initial commit.

The source tree contained 1,099 tracked files. The import commit contains 1,092 source files, including 1,062 under plugin directories, 28 shared cards, the root license and the root ignore rules. The original destination README remained in place at import. Rebranding retained all 1,092 imported files, with five path renames. The final tree contains 1,097 tracked files including the repository README and four import records.

[Source inventory](source-inventory.tsv) records the Git mode, blob ID, SHA-256 and disposition of every tracked upstream file. Before rebranding, each copied file was hashed and its executable bit checked against the pinned source. Every staged imported path then matched the source Git blob ID and mode. To reproduce the comparison, list the pinned source and import commit with `git ls-tree -rz` in their separate checkouts, compare the imported rows, and hash each selected blob from `git cat-file blob <blob-id>` with SHA-256. The resulting plugin path counts and all 32 license, notice or provenance-source files were compared again after rebranding. Security's separate Apache-2.0 provenance ledger still matches the bytes of every file it attests to.

Excluded source paths and reasons:

| Path | Reason |
| --- | --- |
| `.github/CODEOWNERS` | Upstream maintainer routing |
| `.github/ISSUE_TEMPLATE/bug.yml` | Upstream issue routing |
| `.github/ISSUE_TEMPLATE/config.yml` | Upstream support links |
| `.github/workflows/tests.yml` | Upstream CI |
| `CONTRIBUTING.md` | Upstream contribution instructions |
| `README.md` | Upstream promotional landing page |
| `assets/hermes-official-plugins-banner.jpg` | Upstream promotional banner |

Upstream Git history was excluded. The destination has its own history and its sole remote is its GitHub origin. The source files were copied as ordinary files. The destination has no source submodule, subtree, workflow or upstream synchronization.

| Plugin directory | Source files | Final files |
| --- | ---: | ---: |
| `accent-picker` | 8 | 8 |
| `advanced-delegation` | 41 | 41 |
| `agent-importers` | 29 | 29 |
| `blender` | 8 | 8 |
| `bubblewrap` | 24 | 24 |
| `camofox` | 28 | 28 |
| `claude-subscription-directsdk` | 96 | 96 |
| `elevenlabs-music` | 35 | 35 |
| `elevenlabs-sound-effects` | 33 | 33 |
| `feishu` | 68 | 68 |
| `google` | 18 | 18 |
| `google-meet` | 29 | 29 |
| `hermes-mobile-app-connector` | 48 | 48 |
| `hermes-security` | 264 | 264 |
| `homeassistant` | 22 | 22 |
| `langfuse` | 16 | 16 |
| `mcp-serve` | 18 | 18 |
| `memory-wiki` | 33 | 33 |
| `meshy` | 52 | 52 |
| `qqbot` | 33 | 33 |
| `rea` | 13 | 13 |
| `singularity` | 14 | 14 |
| `snyk` | 7 | 7 |
| `spotify` | 29 | 29 |
| `teams-pipeline` | 27 | 27 |
| `touchdesigner` | 27 | 27 |
| `weixin` | 23 | 23 |
| `xchat` | 19 | 19 |

## Rebranding scope

Product copy, help text, labels, comments, examples, selected repository links, and private JavaScript package labels use elnox branding. Installation examples for this collection use its explicit Git source because an unqualified catalog entry can resolve to the upstream repository. Upstream qualification and provenance references identify their original product. Shared upstream card artwork and nested assets remain in source. The README pages no longer use the inherited promotional cards as banners.

The [manifest record](manifest-review.tsv) covers all 28 root manifests. Static comparison verified preserved identifiers, version floors, registrations, settings values, dependencies and permissions. Meshy and REA use the existing `com.nousresearch.elnox` key read by the pinned application's `elnox_cli/agent_plugins.py`. The extension contents and approval and timeout declarations are identical to the source.

Mechanical Python references use the existing `elnox_cli`, `elnox_constants`, `elnox_state` and `elnox_yaml` namespaces where the target exists. Matching accessors include `get_elnox_home`, `get_elnox_dir`, `elnox_home_key` and `elnox_user_agent`. The desktop import specifier is `@elnox/plugin-sdk` and the web globals are `__ELNOX_PLUGIN_SDK__` and `__ELNOX_PLUGINS__`. Type declarations, resolver examples, existing fixture references and checked-in bundle references were updated directly. Existing client wrapper markers use their exact `ELNOX_*` counterparts in `agent/auxiliary_client.py`. The routing ledger looks up the `elnox` executable by default and retains its existing `--hermes` option.

Five paths changed. No plugin directory was renamed.

| Before | After |
| --- | --- |
| `agent-importers/skills/openclaw-migration/scripts/openclaw_to_hermes.py` | `agent-importers/skills/openclaw-migration/scripts/openclaw_to_elnox.py` |
| `mcp-serve/hermes_tools.py` | `mcp-serve/elnox_tools.py` |
| `mcp-serve/tests/test_hermes_tools.py` | `mcp-serve/tests/test_elnox_tools.py` |
| `assets/hermes-mobile-app-connector.jpg` | `assets/elnox-mobile-app-connector.jpg` |
| `assets/hermes-security.jpg` | `assets/elnox-security.jpg` |

The [file ledger](rebranding-ledger.tsv) records the changed paths, representative before and after text, identifier changes and potential impact. The rebrand commit diff is the full record of changed lines. Python distribution names remain in the original package metadata. Dependencies and package versions were preserved.

## Preserved references and contracts

| Reason | Examples and consumers |
| --- | --- |
| Licensing, authorship and provenance | Original `LICENSE`, `NOTICE`, third-party notices, author fields, copyright statements, upstream issue and PR citations, Apache-2.0 provenance and historical verification. |
| Loader, catalog and storage identity | `requires_hermes` is read by `elnox_cli/plugins_manifest.py`. `hermes-security` and `hermes-mobile-app-connector` are existing catalog, configuration and route identities. `hermes-memory-wiki` is the upstream catalog name, distinct from the installed name `memory-wiki`. |
| Storage and operating environment | Legacy environment variables such as `HERMES_HOME`, `HERMES_GOOGLE_*`, `HERMES_MOBILE_*`, `HERMES_SPOTIFY_*` and `HERMES_LANGFUSE_*`, legacy fallback paths, account-store keys, OAuth configuration and existing profile data. |
| Interoperability | Mobile push headers such as `X-Hermes-Mobile-Device-Token`, the `hermes` payload member, device route IDs, MCP server and tool namespaces, existing wake words, telemetry tags and service names, vendor User-Agent product strings, and security report/schema identifiers. |
| Real upstream names and historical artifacts | Nous model or service names, the sandbox image, informational links to upstream docs, recorded test data and historical assets. The Meshy and REA extension key still contains `nousresearch` because that spelling is the elnox loader contract. |
| Host API gaps | Some legacy private imports and compatibility fallbacks lack verified public elnox equivalents. These are tracked below for an integration review. |

## Service and authentication review

| Category | Dependency and disposition |
| --- | --- |
| 1. Informational or branding | Nous documentation links in Accent Picker, Claude DirectSDK, Feishu, Google and Spotify are upstream reference material. Spotify's `spotify_auth.py` uses its upstream URL as a guide, while token exchanges use Spotify. Historical credits and links remain where they explain provenance. |
| 2. Independent of Nous authentication | Google Gemini API-key profile `gemini` uses the operator's `GOOGLE_API_KEY` or `GEMINI_API_KEY` against Google or a configured API base. Claude DirectSDK uses the operator's official Claude Code login. ElevenLabs, Feishu/Lark, Google Meet, Home Assistant, Langfuse, Meshy, QQ, Snyk, Spotify, Microsoft Graph, Weixin and X Chat use their service credentials, sessions or operator-owned registrations. Blender, TouchDesigner, REA and Camofox use their own server or local installation. Teams optional delivery also depends on configured Linear or Notion credentials. |
| 3. Nous-owned service | Google AI Ultra's desktop OAuth path defaults to the upstream registered client and fetches configuration from Nous Portal. Singularity's default container is `nousresearch/hermes-sandbox:desktop` through `elnox_cli/config_defaults.py`. The registry image is a distribution dependency with a pre-existing configurable image override. |
| 4. Owner decision | Mobile notifications and device wake need a compatible relay, per-install key and app pairing. The source takes its relay URL from operator configuration or the paired app and has no hardcoded Nous relay endpoint. Decide which mobile client, relay and APNs/FCM credentials will be used before integration. Decide whether the default Singularity image may stay or an owner-controlled image is needed. |
| 5. Additional engineering | Google AI Ultra needs its own Google-approved registration, endpoint/configuration and credential lifecycle review. Installing by bare name through the pinned application's catalog may still select upstream sources. Private distribution or default-install changes belong to the application integration phase. |

Nothing in the plugin source requires a Nous Cloud account for the independent provider credentials above. The original Google AI Ultra code, including its auth boundary and service defaults, was copied as source and was never invoked. The credential path remains pending owner approval. The Gemini API-key implementation was preserved separately. No service endpoint or authentication policy has been replaced.

## Compatibility work requiring authorization

| Source location | Finding and proposed next change | Risk if left as imported |
| --- | --- | --- |
| [Google OAuth configuration](../../google/account_auth.py), `fetch_desktop_oauth_config`, `_resolve_desktop_client_credentials`, `google_oauth_config`, `google_auth_handler` and `refresh_access_token` | Integrate an owner-controlled Google-approved registration and review credential enrollment, refresh, disconnect and migration. This is provider authentication engineering. | Google AI Ultra could route to the upstream registration if activated. Keep that path inactive pending authorization and Google approval. |
| [Claude DirectSDK setup](../../claude-subscription-directsdk/directsdk_setup.py), `scrub_hermes_internal_env` | The upstream private child-environment policy path and names differ from the pinned application's `terminal_backends/local_env_policy.py`. Confirm equivalent filtering and authorize an explicit integration change for the security-sensitive import and fallback. | The existing import-error path warns and returns the child environment as supplied, so unrelated credentials may reach a Claude Code child process. |
| [Routing ledger](../../advanced-delegation/skills/model-routing/scripts/route_ledger.py), `hermes_home`; [OpenClaw migration](../../agent-importers/skills/openclaw-migration/scripts/openclaw_to_elnox.py), `main`; [Security storage](../../elnox-security/elnox_security/config.py), `resolve_data_dir` | Standalone code still reads the legacy home environment or fallback paths. Review ownership of existing data, path precedence and migration before changing either the paths or storage contract. | A standalone command may look in a legacy home when the active host uses `ELNOX_HOME`. |
| [X Chat adapter](../../xchat/adapter.py), `XChatAdapter.disconnect` | The legacy fallback imports `release_scoped_lock` from `gateway.status`. The pinned app defines it in `gateway.status_scoped_locks`. Review the lock lifetime and approve the non-branding integration change if needed. | This fallback can fail to release the scoped lock. |
| [Bubblewrap](../../bubblewrap/sandbox.py), [Singularity](../../singularity/singularity_env.py), [Camofox](../../camofox/camofox_policy.py), [Feishu](../../feishu/adapter_choice_cards.py), [Google Meet](../../google-meet/process_manager.py), [MCP Serve](../../mcp-serve/bridge.py), and [Teams Pipeline](../../teams-pipeline/pipeline.py) | Static searches flagged private host imports under `tools.environments`, `tools.credential_files`, `tools.clarify_gateway`, `tools.url_safety`, `tools.send_message_tool` or `tools.transcription_tools`. Some paths have existing fallbacks or compatibility mappings. Resolve the remaining runtime import and signature gaps in a separately approved integration pass. | Import, feature registration, or an optional call path may fail or take its fallback on the pinned host. |
| Application `elnox_cli/plugins_manifest.py`, `requires_hermes_error`; `elnox_cli/version_info.py`, `get_version_info`; `elnox_cli/plugin_catalog.py`, `load_catalog` and `load_catalog_live` | Validate that the planned elnox release satisfies the preserved version floors and resolve private distribution/default-install policy. The reference checkout's packaging version is `0.0.0`, while the loader uses a derived runtime release version. This source inspection does not establish that future release value. | A release below a manifest floor can reject the plugin. The current catalog can select public upstream pins instead of this repository. |
| [Mobile pairing](../../elnox-mobile-app-connector/dashboard/pair_api.py), `pair` route; [relay settings](../../elnox-mobile-app-connector/push/pairing.py), `resolve_relay_settings`; [Singularity image](../../singularity/provider.py), `_default_image` | Confirm compatible mobile app, relay and keys, and approve any protocol migration or image replacement. | Mobile push and device wake depend on a working compatible relay. Singularity's default depends on the upstream image remaining available. |

Preserved features include client and provider registrations, background tasks, hooks, MCP behavior, push and pairing, security checks, sandbox policies and provider authentication paths. Imports and textual rebranding did not establish runtime equivalence. Full testing, integration into the application, migration and functional change approval belong to later work. No plugin or application was executed. No tests, builds, compilers, linters, type checkers or dependency installers were run.
