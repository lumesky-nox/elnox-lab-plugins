# Google Gemini (`google`)

Google model-provider plugin for [elnox agent](https://github.com/lumesky-nox/elnox-lab). The package contains two provider profiles.

- **Google AI Ultra plan (`google-ai-ultra`)** — Upstream account sign-in by browser, pending an approved operator-owned OAuth registration for elnox.
- **Gemini API key (`gemini`)** — Pay-as-you-go inference via `GOOGLE_API_KEY` or `GEMINI_API_KEY` from [Google AI Studio](https://aistudio.google.com/apikey) or Vertex Express.

The imported manifest declares no extra Python dependencies.

## Install

Install directly from this repository after verifying that your elnox release supports the plugin:

```bash
elnox plugins install lumesky-nox/elnox-lab-plugins#google
elnox plugins enable google
```

## Quick Start

### Google AI Ultra plan

Google AI Ultra starts inactive. Enable it only after Google approves your own Desktop OAuth client for the per-user-quota API and scope used by this plugin. Set the following in the intended elnox profile’s secret configuration:

- `GOOGLE_OAUTH_CLIENT_ID` and `GOOGLE_OAUTH_CLIENT_SECRET` for that approved client
- `ELNOX_GOOGLE_AI_ULTRA_APPROVED=true` after receiving approval

Use the provider ID `google-ai-ultra` in profile configuration. Update saved selections from the retired OAuth pilot IDs before signing in.

To remove a saved credential in the retired `solstice` pool, find it with `elnox auth list solstice` and remove it with `elnox auth remove solstice <target>` in the profile that owns it. Google AI Ultra sign-out manages the current provider's credentials.

Sign in with `elnox auth add google-ai-ultra` or use **Sign in with Google (AI Ultra)** in elnox desktop. Client credentials are read from the active profile. They are never downloaded from Nous Portal. Stored grants issued to other clients require a fresh sign-in with the approved client. Local sign-out and Google revocation remain available for existing grants.


### Gemini API key

Set `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) in your elnox profile’s `.env` or via `elnox setup`, then select `gemini` in `elnox model`.

## Documentation

Upstream reference: [Hermes Agent with Gemini](https://hermes-agent.nousresearch.com/docs/guides/google-gemini)

## License and OAuth registration

MIT — see [LICENSE](LICENSE).

Google AI Ultra access requires Google approval for the operator’s own Cloud client registration. The upstream client ID and credentials are reserved for the upstream integration.
