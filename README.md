# Hanpass

Hanpass is a branded, self-hostable AI agent runtime derived from
[NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent).
It keeps the Hermes Agent core capabilities intact while exposing Hanpass as
the user-facing product name, CLI command, terminal skin, dashboard title, and
default configuration home.

## What Changed

- Main command: `hanpass`
- Package name: `hanpass-agent`
- Default local state: `~/.hanpass` on Linux/macOS and `%LOCALAPPDATA%\hanpass` on Windows
- Preferred environment variables: `HANPASS_*`
- Compatibility: legacy `hermes`, `hermes-agent`, `hermes-acp`, and `HERMES_*` remain supported
- Dashboard auth header: `X-Hanpass-Session-Token`, with `X-Hermes-Session-Token` still accepted

## Quick Start

```bash
uv venv .venv --python 3.12
uv pip install -e ".[all,dev]"
hanpass setup
hanpass
```

Common commands:

```bash
hanpass              # Start the terminal agent
hanpass model        # Configure model provider and model
hanpass setup        # Run the setup wizard
hanpass gateway      # Start the messaging gateway
hanpass dashboard    # Start the local web dashboard
hanpass doctor       # Validate local environment
hanpass update       # Update from the Hanpass git remote
```

## Model Configuration

Hanpass keeps the upstream provider and model configuration system. Configure
models through:

- `hanpass setup`
- `hanpass model`
- `~/.hanpass/config.yaml`
- Dashboard settings

For customer-site deployment, keep secrets outside Git. Commit only examples
such as `.env.example` or `cli-config.yaml.example`, then inject real API keys
with `HANPASS_*` environment variables or local config files at deployment time.

## Architecture

Hanpass follows the Hermes Agent architecture:

- Python CLI and orchestration core
- Model provider layer and OpenAI-compatible routing
- Tool and toolset system
- Skills and procedural memory
- Messaging gateway
- TUI frontend
- Local dashboard backend and SPA
- ACP/MCP integrations

The imported upstream revision is recorded in [UPSTREAM.md](UPSTREAM.md).

## License And Attribution

Hanpass is released under the MIT License. The codebase is derived from Hermes
Agent by Nous Research, also MIT licensed. See [LICENSE](LICENSE) and
[NOTICE](NOTICE) for attribution and redistribution details.
