<p align="center">
  <img src="assets/elnox-official-plugins-banner.jpg" alt="Plugin collection artwork" width="100%">
</p>

# Elnox Official Plugins

This repository contains the local Elnox plugin sources. Plugins add integrations, Desktop features, tools, and model providers.

The entries below describe the source packages. Availability in **Capabilities → Plugins** depends on the catalog configured in the app.

<table>
<tr>
<td width="50%" valign="top">
<a href="homeassistant/"><img src="assets/homeassistant.jpg" alt="Home Assistant plugin"></a>
<h3><a href="homeassistant/">Home Assistant</a></h3>
<code>elnox plugins install homeassistant</code>
<p>A gateway platform plus four tools. Elnox watches your Home Assistant event bus, reacts to the state changes you care about, controls devices over the REST API, and replies as Home Assistant notifications. Cron jobs can deliver straight to your phone with <code>deliver=homeassistant</code>.</p>
<p><code>ha_list_entities</code> · <code>ha_get_state</code> · <code>ha_list_services</code> · <code>ha_call_service</code></p>
</td>
<td width="50%" valign="top">
<a href="spotify/"><img src="assets/spotify.jpg" alt="Spotify plugin"></a>
<h3><a href="spotify/">Spotify</a></h3>
<code>elnox plugins install spotify</code>
<p>Seven tools over the Spotify Web API: playback, Spotify Connect devices, the queue, search, playlists, albums and your library, plus <code>elnox spotify login</code> for a loopback PKCE login with your own Spotify developer app. Playback control needs Premium.</p>
<p><code>spotify_playback</code> · <code>spotify_devices</code> · <code>spotify_queue</code> · <code>spotify_search</code> · <code>spotify_playlists</code> · <code>spotify_albums</code> · <code>spotify_library</code></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="claude-subscription-directsdk/"><img src="assets/claude-subscription-directsdk.jpg" alt="Claude Subscription DirectSDK plugin"></a>
<h3><a href="claude-subscription-directsdk/">Claude Subscription DirectSDK</a> <sup>experimental</sup></h3>
<code>elnox plugins install claude-subscription-directsdk</code>
<p>A model provider that runs Elnox turns on your Claude Pro or Max subscription through the official Claude Code CLI, with no separate API key or per-token bill. Elnox keeps its own agent loop, tools, approvals and compaction; the plugin drives the logged-in <code>claude</code> binary as a request-scoped model client, and refuses cleanly with an install hint when Claude Code is missing.</p>
<p>Pick it in <code>elnox model</code> → <b>Claude Code (subscription)</b></p>
</td>
<td width="50%" valign="top">
<a href="memory-wiki/"><img src="assets/memory-wiki.jpg" alt="Memory Wiki plugin"></a>
<h3><a href="memory-wiki/">Memory Wiki</a></h3>
<code>elnox plugins install hermes-memory-wiki</code>
<p>A dashboard and Desktop tab that turns your local session history into browsable subject pages and daily logs, plus a read-only audit panel for <code>MEMORY.md</code> and <code>USER.md</code>.</p>
<p>Dashboard tab · reads local history, writes nothing</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="blender/"><img src="assets/blender.jpg" alt="Blender plugin"></a>
<h3><a href="blender/">Blender</a></h3>
<code>elnox plugins install blender</code>
<p>The official Blender Lab MCP server over stdio, pinned to upstream, with a Blender workflow skill, so Elnox can read and change your Blender scene. Needs Blender 5.1+ with its MCP add-on, Git and uv. Its tools run Python inside Blender, so use trusted workflows.</p>
<p>MCP server + skill · Windows, macOS, Linux</p>
</td>
<td width="50%" valign="top">
<a href="snyk/"><img src="assets/snyk.jpg" alt="Snyk plugin"></a>
<h3><a href="snyk/">Snyk</a></h3>
<code>elnox plugins install snyk</code>
<p>Scan code (SAST), dependencies, container images, IaC and SBOMs through Snyk's first-party MCP server, with the snyk-security-scan workflow skill. Needs Node.js/npm and a free Snyk account.</p>
<p>MCP server + skill · browser login via <code>snyk_auth</code></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="touchdesigner/"><img src="assets/touchdesigner.jpg" alt="TouchDesigner plugin"></a>
<h3><a href="touchdesigner/">TouchDesigner</a></h3>
<code>elnox plugins install touchdesigner</code>
<p>Drive a live TouchDesigner session through 404.zero's free twozero MCP server, which runs inside TouchDesigner itself, with the touchdesigner-mcp workflow skill and 20+ reference files (operators, GLSL, audio-reactive, instancing) bundled.</p>
<p>MCP server + skill · TouchDesigner on macOS or Windows</p>
</td>
<td width="50%" valign="top">
<a href="accent-picker/"><img src="assets/accent-picker.jpg" alt="Accent Picker plugin"></a>
<h3><a href="accent-picker/">Accent Picker</a> <sup>desktop</sup></h3>
<code>elnox plugins install accent-picker</code>
<p>An OKLCH colour wheel in the Elnox Desktop status bar. Drag it and the whole theme retints live, and the pick is restored on the next launch.</p>
<p>Desktop plugin · status bar + palette commands</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="langfuse/"><img src="assets/langfuse.jpg" alt="Langfuse plugin"></a>
<h3><a href="langfuse/">Langfuse</a></h3>
<code>elnox plugins install langfuse</code>
<p>Traces every Elnox turn to Langfuse: one span per turn, one generation per LLM call with usage and cost from Elnox' own pricing (cache and reasoning tokens included), one observation per tool call and subagent. Content capture is sanitized by default, with metadata-only and full modes.</p>
<p>Observability hooks · Langfuse Cloud or self-hosted</p>
</td>
<td width="50%" valign="top">
<a href="rea/"><img src="assets/rea.jpg" alt="REA plugin"></a>
<h3><a href="rea/">REA</a></h3>
<code>elnox plugins install rea</code>
<p>Reverse engineer programs with REA's MCP server: native binaries, .NET assemblies, Electron and JavaScript apps, Android packages, firmware and browser activity, with REA's reverse-engineer-anything workflow skill. Static JavaScript and archive inspection work out of the box; native decompilation needs your own Ghidra, Hopper or IDA. Needs Node.js 22.19+.</p>
<p>MCP server + skill · about 170 tools, loaded on demand</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="xchat/"><img src="assets/xchat.jpg" alt="X Chat plugin"></a>
<h3><a href="xchat/">X Chat</a></h3>
<code>elnox plugins install xchat</code>
<p>Talk to Elnox in X's end-to-end encrypted DMs. Elnox runs as the X account you connect: chat with it in your own self-chat ("message yourself"), or give it a separate account and DM that. Messages are decrypted and encrypted locally with X's official Chat XDK, so X only routes ciphertext. Supports encrypted media, threaded replies, group chats with mention gating, and cron delivery. <code>elnox xchat setup</code> shows which account Elnox will run as and registers its keys. Needs an X developer app with chat API access.</p>
<p>Gateway platform <code>xchat</code> · end-to-end encrypted</p>
</td>
<td width="50%" valign="top">
<a href="singularity/"><img src="assets/singularity.jpg" alt="Singularity/Apptainer plugin"></a>
<h3><a href="singularity/">Singularity/Apptainer</a></h3>
<code>elnox plugins install singularity</code>
<p>A terminal backend that runs Elnox's terminal, file and code tools inside a hardened, rootless Apptainer or Singularity container on this machine, with CPU/memory limits and an optional persistent overlay. Built for HPC clusters and shared machines where Docker isn't available. Formerly built into Elnox core.</p>
<p>Terminal backend <code>terminal.backend: singularity</code> · Linux</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="mcp-serve/"><img src="assets/mcp-serve.jpg" alt="MCP Serve plugin"></a>
<h3><a href="mcp-serve/">MCP Serve</a></h3>
<code>elnox plugins install mcp-serve</code>
<p>Run Elnox as an MCP server: <code>elnox mcp-serve</code> gives Claude Code, Claude Desktop, Cursor, Codex or any MCP client your messaging conversations across every connected platform, live new-message events and sending. <code>--tools</code> (off by default) adds Elnox' web, browser, vision, image generation, skills and TTS tools; terminal, file and kanban tools are never exposed. Formerly <code>elnox mcp-serve</code> in core.</p>
<p>stdio MCP server · 10 conversation tools, +17 with <code>--tools</code></p>
</td>
<td width="50%" valign="top">
<a href="bubblewrap/"><img src="assets/bubblewrap.jpg" alt="Bubblewrap plugin"></a>
<h3><a href="bubblewrap/">Bubblewrap</a></h3>
<code>elnox plugins install bubblewrap</code>
<p>A terminal backend that runs every <code>terminal</code> and <code>execute_code</code> command in its own bwrap sandbox on this machine, at the same paths: read-only root, writable working directory, SSH keys, cloud credentials and the Elnox home hidden, private <code>/tmp</code> and <code>/proc</code>, agent sockets masked, memory, CPU and process limits. No image, no daemon. The file tools (<code>read_file</code>, <code>write_file</code>, <code>patch</code>, <code>search_files</code>) run in the sandbox too.</p>
<p>Terminal backend <code>terminal.backend: bubblewrap</code> · Linux</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="meshy/"><img src="assets/meshy.jpg" alt="Meshy plugin"></a>
<h3><a href="meshy/">Meshy</a></h3>
<code>elnox plugins install meshy</code>
<p>Make 3D models with Meshy's first-party MCP server: text or image to 3D, texturing, rigging and animation, format conversion, and 3D-print preparation (printability repair, multicolor 3MF, split into parts, slicer handoff), with a meshy-3d workflow skill. Elnox asks before every credit-spending call. Needs Node.js 18+ and a Meshy API key (Pro plan).</p>
<p>MCP server + skill · 28 tools, loaded on demand</p>
</td>
<td width="50%" valign="top">
<a href="advanced-delegation/"><img src="assets/advanced-delegation.jpg" alt="Advanced Delegation plugin"></a>
<h3><a href="advanced-delegation/">Advanced Delegation</a></h3>
<code>elnox plugins install advanced-delegation</code>
<p>Two more ways for <code>delegate_task</code> to route subagents. <b>Model routes</b>: the agent picks a named model route per subagent (fast, deep, local...) from a list you write. <b>Profile routes</b>: it runs a subagent as one of your Elnox profiles, with that profile's model, skills and credentials. Only the names and your one-line descriptions reach the model.</p>
<p><code>elnox delegation config</code> · <code>/delegation</code> to switch modes in a chat · Requires a compatible Elnox host</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="camofox/"><img src="assets/camofox.jpg" alt="Camofox plugin"></a>
<h3><a href="camofox/">Camofox</a></h3>
<code>elnox plugins install camofox</code>
<p>Browse with <a href="https://github.com/jo-inc/camofox-browser">Camofox</a>, a self-hosted anti-detection Firefox (Camoufox) behind a local REST server: navigate, accessibility snapshots with clickable refs, click, type, scroll, keys, screenshots analysed by your vision model, read-only JavaScript, and cookie import. Optional persistent profiles keep logins across restarts. Your existing <code>CAMOFOX_URL</code> and <code>browser.camofox</code> settings carry over. Formerly built into Elnox core.</p>
<p>11 browser tools · toolset <code>camofox</code> · needs a running camofox-browser server</p>
</td>
<td width="50%" valign="top">
<a href="elevenlabs-sound-effects/"><img src="assets/elevenlabs-sound-effects.jpg" alt="ElevenLabs Sound Effects plugin"></a>
<h3><a href="elevenlabs-sound-effects/">ElevenLabs Sound Effects</a></h3>
<code>elnox plugins install elevenlabs-sound-effects</code>
<p>Sound effects on demand from <a href="https://elevenlabs.io/docs/capabilities/sound-effects">ElevenLabs</a>: describe a sound ("glass shattering on a tile floor", "90s hip-hop drum loop, 90 BPM") and Elnox generates it, up to 30 seconds and optionally a seamless loop, and sends you the audio file. Uses the same <code>ELEVENLABS_API_KEY</code> as Elnox's ElevenLabs voice; model, format and endpoint are plugin settings.</p>
<p><code>elevenlabs_sound_effect</code> · billed to your ElevenLabs account</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="elevenlabs-music/"><img src="assets/elevenlabs-music.jpg" alt="ElevenLabs Music plugin"></a>
<h3><a href="elevenlabs-music/">ElevenLabs Music</a></h3>
<code>elnox plugins install elevenlabs-music</code>
<p>Songs and instrumentals from <a href="https://elevenlabs.io/docs/overview/capabilities/music">ElevenLabs Music</a>: describe a track or paste your lyrics and Elnox writes, generates and sends it, 3 seconds to 10 minutes. It can redo one section, extend or loop a song, split it into vocal, drum and bass stems, and score a video. Long songs finish in the background and arrive in the chat. In Elnox Desktop each track gets a music card with synced lyrics and a library tab.</p>
<p><code>elevenlabs_music_compose</code> and 7 more · billed to your ElevenLabs account</p>
</td>
<td width="50%" valign="top">
<a href="elnox-security/"><img src="assets/elnox-security.jpg" alt="Security plugin"></a>
<h3><a href="elnox-security/">Security</a></h3>
<code>elnox plugins install elnox-security</code>
<p>Security review for a local repository. Parallel subagents read the code in chunks, check each candidate against the code, and trace whether an attacker can reach it. Optional tests confirm findings in a temporary copy, and an optional grant lets the agent test your running app for an hour. Reports keep evidence, coverage gaps and rejected candidates, export to Markdown, JSON, CSV and SARIF, and get a Security page in Elnox Desktop.</p>
<p><code>security_scan_start</code> and 8 more · <code>/security</code> · <code>elnox security-review</code></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="google-meet/"><img src="assets/google-meet.jpg" alt="Google Meet plugin"></a>
<h3><a href="google-meet/">Google Meet</a></h3>
<code>elnox plugins install google-meet</code>
<p>Elnox joins a Google Meet call you give it, scrapes the live captions into a transcript and does the follow-up work afterwards. Realtime mode lets it speak in the call (its text goes to OpenAI Realtime and the returned speech is played into the call; meeting audio is never sent), and a remote node host runs a listen-only bot on another machine. Only joins meet.google.com URLs you pass in: no calendar scanning, no auto-dial. Known limitation: the agent's bot is stopped when the turn that joined ends (<a href="https://github.com/NousResearch/hermes-official-plugins/issues/518">#518</a>).</p>
<p><code>meet_join</code> and 4 more · <code>elnox meet</code> · Linux and macOS</p>
</td>
<td width="50%" valign="top">
<a href="teams-pipeline/"><img src="assets/teams-pipeline.jpg" alt="Teams Meeting Pipeline plugin"></a>
<h3><a href="teams-pipeline/">Teams Meeting Pipeline</a></h3>
<code>elnox plugins install teams-pipeline</code>
<p>Turns Microsoft Teams meetings into summaries. Graph change notifications on the <code>msgraph_webhook</code> gateway platform become durable jobs that fetch the transcript (or transcribe the recording), summarize it and deliver it to Teams (and to Notion and Linear when those sinks are enabled). An operator CLI lists and re-runs jobs, checks Graph setup and maintains subscriptions. Tested with stand-ins only, not against a real tenant.</p>
<p><code>elnox teams-pipeline</code> · Microsoft Graph app credentials</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="elnox-mobile-app-connector/"><img src="assets/elnox-mobile-app-connector.jpg" alt="Mobile connector plugin"></a>
<h3><a href="elnox-mobile-app-connector/">Elnox Mobile</a></h3>
<code>elnox plugins install elnox-mobile-app-connector</code>
<p>Push notifications and paired device capabilities for the Elnox Agent mobile apps. Delivers encrypted turn replies, approval and input prompts, cron/webhook deliveries (<code>deliver: push</code>) and Live Activity snapshots through a push relay, and exposes permitted Calendar, Reminders, Health, Contacts, location, alarms and timers from a paired phone. Loads quietly with no phone or relay configured.</p>
<p>Platform <code>push</code> · 12 hooks · 16 <code>mobile_*</code> tools</p>
</td>
<td width="50%" valign="top">
<h3>More plugins</h3>
<p>Browse configured sources in Elnox under Capabilities → Plugins.</p>
</td>
</tr>
</table>

## Repository layout

```
elnox-official-plugins/
├── assets/                         # README and catalog art
├── homeassistant/                  # one self-contained plugin per directory
│   ├── plugin.yaml                 #   manifest: name, tools, env vars, Elnox version
│   ├── __init__.py                 #   register(ctx)
│   ├── pyproject.toml              #   plugin dependencies
│   └── tests/                      #   the plugin's own suite
├── blender/                        # portable plugins: plugin.json + mcp.json + skills/
├── accent-picker/                  # Desktop plugins: plugin.yaml + desktop/plugin.js
└── ...
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for working on the source and [LICENSE](LICENSE) for licensing.
