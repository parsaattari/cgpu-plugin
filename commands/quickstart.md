---
description: Install cgpu, initialize local keys, authenticate via device login, and run a dry-run validation.
---

Follow `skills/use-cgpu/SKILL.md` to onboard the user to `cgpu`:

1. Check whether `cgpu` is installed (`command -v cgpu`); if missing, install with `uv tool install confidential-gpus` (provides the `cgpu` CLI).
2. Run `cgpu init --json` if `~/.cgpu` is not initialized (check with `cgpu whoami --json` first rather than reading `~/.cgpu/` files).
3. Run `cgpu login --device` and relay the verification link immediately so the user can sign in without pasting API keys into chat.
4. If the workspace has a `.jsonl` dataset and training entrypoint, validate with `cgpu data seal <path> --json` and `cgpu run <dir> --dry-run --json`.
