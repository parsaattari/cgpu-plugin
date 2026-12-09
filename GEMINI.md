# cgpu Gemini CLI extension

Use `cgpu` to run PyTorch training, fine-tuning, RL post-training, and private inference on encrypted B200 and B300 nodes.

- Four commands in order: `cgpu init`, `cgpu data seal`, `cgpu dev`, `cgpu run`.
- Always pass `--json` on `cgpu` CLI commands.
- Authenticate with `cgpu login --device` and relay the verification URL to the user instead of asking for API keys in chat.
- Do not read `~/.cgpu/identity.json`, `~/.cgpu/config.json`, `~/.cgpu/datasets/*.json`, or `~/.cgpu/jobs/*.json`; run `cgpu whoami --json` and `cgpu data list --json` instead.
- Load `skills/use-cgpu/SKILL.md` for full setup, job submission, quota handling, and hardware verification workflows.
