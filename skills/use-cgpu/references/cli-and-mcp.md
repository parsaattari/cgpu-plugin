# CLI, REST, and MCP Reference

- Base URL: `https://cgpu-production.up.railway.app`
- Hosted MCP URL: `https://cgpu-production.up.railway.app/mcp`
- OpenAPI Schema: `https://cgpu-production.up.railway.app/openapi.json`
- Agent Docs Index: `https://cgpu-production.up.railway.app/llms.txt`

## Local CLI commands (`--json`)

| Command | Arguments and common flags | Notes |
|---|---|---|
| `cgpu init` | `--api-key`, `--control-plane-url`, `--kbs-url`, `--force`, `--json` | Creates Ed25519 + X25519 keys in `~/.cgpu` |
| `cgpu login` | `--device`, `--api-key`, `--verify/--no-verify`, `--json` | Prefer `--device` for interactive agent sessions |
| `cgpu whoami` | `--json` | Prints active user, URLs, and public keys |
| `cgpu data seal` | `<path> --dataset-id <id> --records-per-shard <n> --upload/--no-upload --json` | Encrypts JSONL records with `AES-256-GCM` and builds Merkle root |
| `cgpu data list` | `--json` | Lists locally sealed datasets and Merkle roots |
| `cgpu dev` | `[target] --gpu b200\|b300 --ttl <min> --local-check --json` | Interactive encrypted session (coming) |
| `cgpu run` | `<code_dir> --dataset-id <id> --gpu b200\|b300 --nodes <n> --workload <kind> --orchestrator <cli\|kubernetes\|slurm> --spot/--on-demand --ttl <min> --entrypoint <file> --job-id <id> --failover-attempts <n> --dry-run --json` | Seals code, signs `JobPolicy`, registers with KBS, launches job |
| `cgpu serve` | `<code_dir> --gpu b200\|b300 --nodes <n> --spot/--on-demand --ttl <min> --entrypoint <file> --job-id <id> --json` | Starts L4 RA-TLS private inference endpoint |
| `cgpu status` | `[job_id] --json` | Fleet summary, active burn, TTLs, and job telemetry |
| `cgpu verify` | `<job_id> --json` | Verifies KBS audit receipt against local digests and GPU CC mode |
| `cgpu checkpoint pull` | `<job_id> -o <path> --json` | Verifies SHA-256 anti-rollback manifest and decrypts weights |
| `cgpu down` | `[job_id] [--all] --json` | Terminates instances, wipes memory, confirms `$0.00/hr` |
| `cgpu capacity request` | `--email <email> --name <name> --company <co> --gpus <shape> --duration <len> --orchestrator <orch> --kms <kms> --json` | Requests B200 or B300 cluster capacity |
| `cgpu capacity list` | `--json` | Lists submitted capacity requests for authenticated user |
| `cgpu doctor` | `--offline --json` | Verifies Python, `0600` key permissions, and scheduler/KBS health |
| `cgpu mcp` | `--json` | Runs local stdio MCP server |

## Exit codes

- `0`: Success
- `2`: Usage, validation, not found, or conflict error
- `3`: `AUTH_REQUIRED` (run `cgpu login --device`)
- `4`: `CLUSTER_QUOTA_REQUIRED` (run `cgpu run ... --dry-run --json` locally and submit `cgpu capacity request --email ... --json`)
- `5`: Attestation or cryptographic integrity failure
- `6`: Service error or `NETWORK_UNREACHABLE` (run `cgpu doctor --json`)

## Hosted MCP vs local CLI

- **Hosted `/mcp`**: Fleet status, job listing and inspection, provider region health, hardware receipt inspection (`cgpu_verify_hardware_receipt`), and sales capacity requests. Does not access `~/.cgpu`.
- **Local CLI / `cgpu mcp`**: Local key generation, `AES-256-GCM` dataset sealing, Ed25519 policy signing, local checkpoint unsealing, and local verification.
