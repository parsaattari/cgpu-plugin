# cgpu plugin

Official multi-platform agent plugin for [cgpu](https://cgpu.dev): encrypt datasets locally, run PyTorch on hardware-verified NVIDIA B200 and B300 GPUs, verify 17-chip hardware trust receipts, and monitor jobs without exposing local cryptographic keys to LLM context.

## What is included

- **Skill (`skills/use-cgpu/SKILL.md`)**: Guided workflows for onboarding (`cgpu init`, `cgpu login --device`, `--dry-run`), dataset sealing (`cgpu data seal`), training/RL/inference (`cgpu run`, `cgpu serve`), quota handling (exit code `4`), verification (`cgpu verify`), checkpoint decryption, and billing teardown (`cgpu down`).
- **Hosted MCP (`mcp_config.json`, `.mcp.json`, `gemini-extension.json`)**: Connects to `https://cgpu.dev/mcp`.
- **Key-protection hook (`hooks.json`, `hooks/hooks.json`, `hooks/protect_cgpu_keys.py`)**: `PreToolUse` guard blocking direct reads of `~/.cgpu/identity.json`, `~/.cgpu/config.json`, `~/.cgpu/datasets/`, and `~/.cgpu/jobs/` and directing agents to `cgpu whoami --json` and `cgpu data list --json`.
- **Always-on agent rules (`rules/AGENTS.md`, `GEMINI.md`)**: Enforces `--json` output, device login, and secret hygiene.
- **Slash commands (`commands/`)**: `/cgpu:quickstart`, `/cgpu:verify`, and `/cgpu:capacity`.

## Install

### CLI package

The `confidential-gpus` PyPI package installs the `cgpu` command on Python 3.11 or newer, so every command you run afterward is still `cgpu --version`, `cgpu init`, and so on:

```bash
uv tool install confidential-gpus
# Or install with pipx or pip
pipx install confidential-gpus
pip install confidential-gpus

cgpu --version
```

### Claude Code

```bash
claude plugin marketplace add parsaattari/cgpu-plugin
claude plugin install cgpu
```

### Antigravity

Clone or copy this directory into `~/.gemini/config/plugins/cgpu` (or install from the repository), then enable `cgpu` in Customizations.

### OpenAI Codex

Copy `skills/use-cgpu/` into `~/.codex/skills/use-cgpu/` and append `rules/AGENTS.md` to your project `AGENTS.md`, or register `https://cgpu.dev/mcp` in `~/.codex/config.toml`.

### Cursor

Copy `.mcp.json` into your project root (or `~/.cursor/mcp.json`) and add `rules/AGENTS.md` to `.cursor/rules/`.

### Gemini CLI

```bash
gemini extensions install https://github.com/parsaattari/cgpu-plugin
```

### ChatGPT Connectors and Grok

Connect the remote MCP server URL directly:

```text
https://cgpu.dev/mcp
```

See [integrations/chatgpt-and-grok/README.md](https://github.com/parsaattari/confidential-gpus) for OpenAPI Custom GPT and Grok setup.

## License

Apache-2.0. See [LICENSE](LICENSE).
