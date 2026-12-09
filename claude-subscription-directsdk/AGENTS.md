# Claude Subscription DirectSDK development notes

Standalone elnox model-provider plugin: elnox talks to a native Claude Code child over a
loopback relay, on the user's Claude subscription. `model_catalog.py` is the pinned route table,
`__init__.py` is the provider profile elnox core queries, `directsdk.py` is the transport,
`admission.py` is the single-request gate. Tests import elnox core from a checkout
(`HERMES_AGENT_REPO`, default `~/.hermes/hermes-agent`).

## Invariant: elnox core never guesses a window for a route we serve

Native Claude Code runs a plain model id inside its 200K gateway default and selects the 1M
window only for an explicit `[1m]` route. elnox core, when a provider profile returns no
window, falls back to a family-substring guess (`claude-opus-5` matched `claude-opus-5-5` → 1M).
Those two disagreeing is the failure class this file exists for: elnox packs a 1M
conversation, the CLI rejects it at 200K, and the user reads a "server rejected this request
as too large, but this conversation is only 128K" error that blames the server.

- `Profile.get_model_context_length` answers for every plain id: the pinned window, else
  `200_000`. Returning `None` for a plain id is a regression, whatever the reason.
  `tests/test_directsdk_models.py::test_catalog_windows_match_explicit_native_routes` guards it;
  do not weaken the unpinned assertions.
- `native_model()` appends `[1m]` only for ids pinned at 1M. An unpinned id is sent bare and
  reported as 200K. A user typing a brand-new id gets a working 200K session, never a broken
  1M one.
- Discovery lists every model the CLI advertises; the pinned table adds metadata only. Never
  filter the picker down to the table.
- Discovery reads the account's own picker, which Claude Code serves only first-party (behind any
  `ANTHROPIC_BASE_URL` it logs `[servedCatalog] off (not_first_party)`). The `initialize`
  handshake therefore runs without the relay unless the environment carries an auth/backend
  override; it must never send a user turn.

## Upstream model catalog maintenance

Anthropic ships a model → this PR lands the same day, and the catalog pin bump follows within
the hour (below). Do not wait for hermes-agent's own static Anthropic list; it lagged Opus 5.5
too. Vendor truth is https://code.claude.com/docs/en/model-config ("Extended context" for the
window and which plans include it; the model table for the minimum CLI version).

1. `model_catalog.py::CONTEXT_WINDOWS` — canonical id (hyphenated, as the CLI spells it) and
   window from the docs. Do not copy a window from a sibling model.
   A model Anthropic grants per organization (Mythos: verified organizations only) also goes in
   `ACCESS_GATED`: it keeps its window, thinking policy and capabilities, but it is never
   appended to the picker or listed in `fallback_models`, so only an account whose own picker
   offers it sees it. Pinning must never reveal a gated model to everyone.
2. `ALIASES` — move the family alias (`opus`, `sonnet`, `fable`, `haiku`) when the docs move it.
3. `MANDATORY_THINKING` / `NO_ADAPTIVE_THINKING` if the docs say thinking cannot be turned off
   or adaptive thinking 400s (mandatory: Fable, Opus 5.5, Sonnet 5.5, Haiku 5.5 and Mythos; no adaptive:
   Haiku 4.5 today). Mirror what `agent/anthropic_adapter.py` in hermes-agent encodes; if the two
   disagree, fix both. Opus 5.5 was settled by #22: the docs say thinking cannot be turned off
   there and the API 400s the disable exactly as on Fable. Core's
   `_MANDATORY_THINKING_CLAUDE_SUBSTRINGS` still needs the Haiku 5.5 entry.
4. `tests/test_directsdk_models.py::EXPECTED` (or `GATED` for access-gated routes) — one row per route, window included. The test
   drives the fake CLI and checks the argv elnox actually sends.
5. `README.md` → Requirements: the minimum Claude Code version the model needs.
6. Bump `plugin.yaml` `version` when a route changes; a pin bump alone does not surface in
   `elnox plugins list`.

## Upstream distribution history

The original Hermes distribution used an upstream catalog pin separate from the plugin repository. This elnox repository has its own Git history and explicit install source. Upstream catalog and release operations belong to Nous Research.

## Verification

```
HERMES_AGENT_REPO=~/.hermes/hermes-agent python -m pytest -q
```

The upstream suite covered Ubuntu, macOS and Windows. Integration verification for this repository is tracked separately.

## Contributor PRs

Teknium served as upstream merge arbiter. Verify a PR's premise against the vendor docs and a real
red-on-main / green-on-head run before anything else; salvage (cherry-pick + fixup, or a slim
redo with `Co-authored-by`) rather than iterate on the contributor's branch; never merge a PR
that re-opens a ruled question (`[1m]` routing and the 200K-vs-1M billing question are settled
by #8/#11 and the docs) without new evidence. The `ANTHROPIC_BASE_URL` guard is fail-closed and
plugin-owned; a knob that forwards the subscription bearer to a third-party host is a policy
change, not a feature.
