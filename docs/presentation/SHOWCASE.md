<p align="center"><img src="images/banner-en.png" alt="Hermes Teams Voice (public skeleton)"></p>

# Hermes Teams Voice (public skeleton): showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

Package skeleton for a Microsoft Teams voice plugin for Hermes Agent.

Download: [PowerPoint](hermes-plugin-teams-voice-en.pptx) · [PDF](hermes-plugin-teams-voice-en.pdf)

## What you can and cannot do with it

| Before | With this project |
| --- | --- |
| You want to see how a pip plugin is found by Hermes | A minimal working entry point package |
| You need to prepare configuration before the full build | The settings of the full build are documented here |
| You expect Teams calls to work after pip install | They do not: the media bridge is not in this package |

## What is really here

<img src="images/features-en.png" alt="Installable package; Entry point; Honest stub; Reference settings">

## What Hermes does with this package

<img src="images/flow-en.png" alt="Install → Enable → Discover → Register">

## Files in this repository

| Part | What it does |
| --- | --- |
| hermes_teams_voice/__init__.py | Module description and the register(ctx) stub |
| pyproject.toml | Package metadata, entry point, optional numpy extra |
| .github/workflows/ | Build check, package publishing and releases |

## Check the packaging

1. Install the package into the Hermes environment
2. Add teams_voice to plugins.enabled and restart Hermes
3. Look for the skeleton warning in the log

```bash
# inside the Python environment that runs Hermes
uv pip install --python /path/to/hermes/venv/bin/python \
  -e ./hermes-plugin-teams-voice    # your clone

# ~/.hermes/config.yaml
#   plugins:
#     enabled:
#       - teams_voice
```

## Read this first

- **No calls, no CLI, no tools.** The hermes teams-voice command and the WebSocket bridge exist only in the full build
- **Media worker is separate.** The full build also needs a worker that joins the Teams call
- **No test suite.** CI builds and checks the package, there are no functional tests

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hermes-plugin-teams-voice-en.pdf)
