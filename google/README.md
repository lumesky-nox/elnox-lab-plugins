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

The source includes the `google-ai-ultra` profile and its original desktop OAuth implementation. Leave this path inactive for elnox. It needs a Google-approved client registration owned by the elnox operator and a review of the OAuth configuration and credential lifecycle. The imported default identifies the upstream registration and reaches Nous Portal.

### Gemini API key

Set `GEMINI_API_KEY` (or `GOOGLE_API_KEY`) in your elnox profile’s `.env` or via `elnox setup`, then select `gemini` in `elnox model`.

## Documentation

Upstream reference: [Hermes Agent with Gemini](https://hermes-agent.nousresearch.com/docs/guides/google-gemini)

## License and OAuth registration

MIT — see [LICENSE](LICENSE).

Google AI Ultra access requires Google approval for the operator’s own Cloud client registration. The upstream client ID and credentials are reserved for the upstream integration.
