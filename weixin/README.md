# Weixin (personal WeChat) for elnox agent

> Part of [elnox plugins](../README.md). Formerly built into [Hermes Agent](https://github.com/NousResearch/hermes-agent) core (`plugins/platforms/weixin`).

Gateway platform `weixin`: connects a personal WeChat account to elnox through Tencent's iLink Bot API.
It long-polls `getupdates` for inbound messages, echoes each peer's `context_token` on replies, and moves
images, video, voice and documents through the AES-128-ECB encrypted CDN. Cron jobs and `send_message`
deliver with `deliver=weixin` (home channel `WEIXIN_HOME_CHANNEL`), with or without a running gateway.

This plugin is **installed and enabled by default on every elnox home** (catalog `default: true`). It does
nothing until you log in: with no `WEIXIN_*` credentials the gateway never starts the adapter.

**If you already used Weixin with elnox, you don't need to change anything:** same platform name, same
`WEIXIN_*` env vars, same `platforms.weixin` config keys, same QR-login account files under
`<HERMES_HOME>/weixin/accounts/`. `elnox update` (or the first start after updating) installs it for you.

## Install

Install directly from this repository:

```bash
elnox plugins install lumesky-nox/elnox-lab-plugins#weixin
```

Python dependencies: `aiohttp` and `cryptography` (resolved under elnox's own pins). Needs a host meeting the upstream Hermes version floor of `0.22.3` or newer.

## Set up

```bash
elnox gateway setup   # pick Weixin / WeChat
```

The wizard opens Tencent's iLink QR login in the terminal; scan and confirm with WeChat. elnox saves
`WEIXIN_ACCOUNT_ID`, `WEIXIN_TOKEN` and `WEIXIN_BASE_URL` to the profile's `.env`, then asks how DMs and
groups are authorized.

| Env var | Meaning |
|---|---|
| `WEIXIN_ACCOUNT_ID`, `WEIXIN_TOKEN` | iLink bot identity from the QR login (both required) |
| `WEIXIN_BASE_URL`, `WEIXIN_CDN_BASE_URL` | iLink API / media CDN base URLs |
| `WEIXIN_DM_POLICY` | `pairing` (default), `open`, `allowlist`, `disabled` |
| `WEIXIN_GROUP_POLICY` | `disabled` (default), `open`, `allowlist` |
| `WEIXIN_ALLOWED_USERS`, `WEIXIN_GROUP_ALLOWED_USERS`, `WEIXIN_ALLOW_ALL_USERS` | access lists |
| `WEIXIN_HOME_CHANNEL`, `WEIXIN_HOME_CHANNEL_NAME` | default chat for cron / notifications |
| `WEIXIN_SPLIT_MULTILINE_MESSAGES` | send each line of a reply as its own message |

The same keys work under `platforms.weixin.extra` in `config.yaml`.

QR login connects an iLink bot identity (e.g. `...@im.bot`), not a scriptable personal account. Ordinary
WeChat groups usually cannot invite it, so DMs are the reliable channel.

## Quoted replies

When someone replies to an earlier message, iLink delivers the reply-to as `ref_msg` and the adapter
prefixes the inbound message text so the agent can tell the message was a reply:

| `ref_msg` contents | prefix |
|---|---|
| quoted body inline, as text | `[引用: <title \| body>]` |
| quoted media | `[引用媒体: <title>]` |
| `title` only, no body | `[引用: <title>]` |
| an id only (`message_item.msg_id` or `ref_msg.svr_id`) | `[引用: msg <id>]` |
| a `ref_msg` with nothing usable | `[引用: 内容不可用]` |

The id-only rows are a deliberate degradation, not a missing feature: iLink exposes no endpoint
(`getupdates`, `sendmessage`, `sendtyping`) that resolves a `msg_id` back to the quoted body, so the
marker names the quote instead of restating it. Only the first `ITEM_TEXT` item's `ref_msg` is
inspected. The degraded path never logs the quoted title or body — one debug line records the shape
(`item_type`, whether an id and a title exist) and nothing else.

## Tests

```bash
cd weixin && PYTHONPATH=/path/to/hermes-agent python -m pytest -q
```
