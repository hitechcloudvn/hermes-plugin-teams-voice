<p align="center"><img src="docs/presentation/images/banner-en.png" alt="Hermes Teams Voice (public skeleton): Package skeleton for a Microsoft Teams voice plugin for Hermes Agent"></p>

# Hermes Teams Voice (public skeleton)

**English** · [Tiếng Việt](README.vi.md)

This repository holds the **public skeleton** of the `teams_voice` plugin for [Hermes Agent](https://hermes-agent.nousresearch.com). It installs, imports and is discovered by Hermes, but it does not handle calls: `register(ctx)` only writes a log line saying that the full media bridge is in a private build. Use it to study or test plugin packaging, and to read the interface of the full build.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hermes-plugin-teams-voice-en.pptx), [PDF](docs/presentation/hermes-plugin-teams-voice-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What is really here: Installable package; Entry point; Honest stub; Reference settings"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Install → Enable → Discover → Register"></p>

## Status

| Part | In this repository |
|---|---|
| Python package, entry point, type marker | Yes |
| `teams-voice` command, status tool, session hook | No, full build only |
| HMAC WebSocket bridge, realtime and streaming modes | No, full build only |
| Media worker that joins the Teams call | No, separate component |

The rest of this page separates what you can run today from what is documented for the full build.

## Install the skeleton

Install into the **same Python environment as Hermes**. The installer usually puts it under `~/.hermes/.../venv`:

```bash
find ~ -path "*/.hermes/*/venv" -type d 2>/dev/null

uv pip install --python /path/to/hermes/venv/bin/python \
  "git+https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git"
```

For development, install a local checkout in editable mode:

```bash
git clone https://github.com/hitechcloudvn/hermes-plugin-teams-voice.git
uv pip install --python /path/to/hermes/venv/bin/python -e ./hermes-plugin-teams-voice
```

Plugins installed with pip are opt-in, and `hermes plugins enable` does not see them. Enable the plugin in `~/.hermes/config.yaml`:

```yaml
plugins:
  enabled:
    - teams_voice
```

After a restart, the Hermes log shows a warning from `hermes_teams_voice` that only the public skeleton is installed. That is the expected result.

## How Hermes loads it

```toml
[project.entry-points."hermes_agent.plugins"]
teams_voice = "hermes_teams_voice"
```

Hermes imports `hermes_teams_voice` and calls `register(ctx)`. In the full build this function registers the `teams-voice` command, a status tool and a session hook. Here it only logs. Do not keep another plugin named `teams_voice` in the same Hermes installation, because the names collide.

## Reference: the full build

This section describes the private build. None of it works with the public package.

- A WebSocket bridge authenticated with HMAC, at `ws://host:port/voice/msteams/stream`, that a media worker connects to
- Two conversation modes: realtime (speech to speech, OpenAI or Azure) and streaming (speech to text, agent, text to speech)
- Camera and screen vision, avatar cues, group call behaviour, DTMF, English and Arabic
- Meeting minutes and file sending through SharePoint

Its settings live in the files of Hermes. Non-secret values go in `~/.hermes/config.yaml`:

```yaml
plugins:
  enabled:
    - teams_voice                          # entry-point plugins are opt-in
  entries:
    teams_voice:
      config:
        shared_secret: ${TEAMS_VOICE_SHARED_SECRET}   # MUST byte-match the worker's secret
        host: 127.0.0.1
        port: 8443                         # voice WS the worker dials: ws://host:port/voice/msteams/stream
        share_point_site_id: ${TEAMS_SHAREPOINT_SITE_ID}  # optional: attach files/minutes to the chat
        meeting_recap: true                # optional: post minutes at call end
        allowlist: []                      # optional: caller AAD object ids (empty = allow all)
        session_scope: per-call            # per-call | per-thread | per-aad
        # Realtime (speech-to-speech) brain - Azure OpenAI Realtime:
        realtime:
          backend: azure                   # azure | openai
          azure_endpoint: https://<your-azure-resource>.cognitiveservices.azure.com
          azure_deployment: gpt-realtime
          azure_api_version: 2025-04-01-preview
          voice: cedar
          api_key: ${AZURE_FOUNDRY_API_KEY}
          vad_threshold: 0.5
          prefix_padding_ms: 300
          silence_duration_ms: 500
```

Secrets go in `~/.hermes/.env`:

```bash
TEAMS_VOICE_SHARED_SECRET=<same value as the media worker>
AZURE_FOUNDRY_API_KEY=<azure-openai-key>       # or OPENAI_API_KEY
TEAMS_SHAREPOINT_SITE_ID=<host>,<siteGuid>,<webGuid>   # optional
```

The shared secret must be identical, byte for byte, to the one of the media worker, or the handshake fails. An empty `allowlist` accepts every caller. For the public OpenAI API use `backend: openai`, `model: gpt-realtime`, `api_key: ${OPENAI_API_KEY}` and remove the `azure_*` keys.

## Requirements

- A working Hermes Agent installation
- Python 3.10 or newer; `aiohttp` is installed with the package
- Optional `numpy` extra, used by the full build for audio resampling

## Development

CI builds the wheel and the source archive, checks the metadata with `twine check --strict` and verifies that the licence is present. To do the same locally:

```bash
python -m pip install build twine
python -m build
python -m twine check --strict dist/*
```

## License

MIT, see [LICENSE](LICENSE). © 2026 HiTechCloud.VN. Maintained by [HiTechCloud.VN](https://hitechcloud.vn).

## Repositories

[![CI](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/ci.yml)
[![Release](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/release.yml/badge.svg)](https://github.com/hitechcloudvn/hermes-plugin-teams-voice/actions/workflows/release.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

- GitHub: <https://github.com/hitechcloudvn/hermes-plugin-teams-voice>
- GitLab: <https://gitlab.com/hitechcloudvn/hermes-plugin-teams-voice>

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md)
