# cgpu Agent Rules

Follow these safety and operational rules whenever working with `cgpu`:

1. **Always pass `--json`** on `cgpu` CLI commands (`cgpu init --json`, `cgpu whoami --json`, `cgpu data seal ... --json`, `cgpu data list --json`, `cgpu run ... --json`, `cgpu verify ... --json`, `cgpu status --json`, `cgpu down ... --json`) so outputs are structured and unambiguous.
2. **Use `cgpu login --device` for authentication.** Do not ask the user to paste `cgpu_sk_...` API keys into chat or prompt text. Run `cgpu login --device` and relay the verification URL immediately.
3. **Do not read private key files directly.** Do not inspect, cat, grep, or open `~/.cgpu/identity.json`, `~/.cgpu/config.json`, `~/.cgpu/datasets/*.json`, or `~/.cgpu/jobs/*.json`. Use `cgpu whoami --json` and `cgpu data list --json` instead.
4. **Respect the four-command workflow in order:** `cgpu init`, `cgpu data seal`, `cgpu dev`, `cgpu run`.
5. **Handle exit code `4` (`CLUSTER_QUOTA_REQUIRED`) constructively.** When cluster quota is not yet assigned, validate locally with `cgpu run <dir> --dry-run --json` and offer to submit a request via `cgpu capacity request --json` or `https://cgpu-production.up.railway.app/request-capacity`.
