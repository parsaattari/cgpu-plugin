---
name: use-cgpu
description: >
  Operate cgpu confidential GPU infrastructure: install the cgpu CLI, initialize
  local Ed25519 and X25519 keys, sign in via device login, seal JSONL datasets
  locally with AES-256-GCM and Merkle trees, launch PyTorch training, RL
  post-training, fine-tuning, and private inference on verified NVIDIA B200 and
  B300 nodes, verify 17-chip hardware trust receipts, decrypt checkpoints, stop
  billing, and request cluster capacity. Use whenever the user mentions cgpu,
  confidential GPUs, encrypted training, hardware attestation, B200 or B300
  nodes, KBS key release, RA-TLS inference, or Kubernetes/Slurm enclave runs.
---

# Use cgpu

`cgpu` runs PyTorch training, fine-tuning, RL post-training, and private inference on encrypted NVIDIA B200 and B300 nodes across untrusted hosts. Datasets, weights, code, and keys stay encrypted in hardware, and you check all 17 chip signatures per node (1 CPU, 8 GPUs, 8 ConnectX-8 network cards) before any key is released.

The workflow is four commands in order:

1. `cgpu init`
2. `cgpu data seal`
3. `cgpu dev`
4. `cgpu run`

Always pass `--json` on every `cgpu` CLI command so outputs are structured and easy to parse.

## Trust boundary and tool routing

Choose the operation path based on whether the task needs local `~/.cgpu` keys and files or scheduler status:

- **Local `cgpu --json` CLI (default in coding environments):** Use for key generation (`cgpu init --json`), device login (`cgpu login --device`), local dataset encryption (`cgpu data seal ... --json`), code bundling and policy signing (`cgpu run ... --json`, `cgpu serve ... --json`), dry-run validation (`--dry-run --json`), local checkpoint decryption (`cgpu checkpoint pull ... --json`), and local receipt verification (`cgpu verify ... --json`).
- **Local `cgpu mcp` (stdio MCP server):** Use when an editor or local agent prefers MCP tool calls for local encryption, policy signing, or `~/.cgpu` inspection without exposing raw key files to the model.
- **Hosted remote `/mcp` (`https://cgpu.dev/mcp`):** Use in cloud chat agents (ChatGPT Connectors, Grok, Claude web) or when local CLI access is unavailable. Remote `/mcp` reads fleet burn, job status, provider region health, and attestation audit receipts (`cgpu_verify_hardware_receipt`), and submits capacity requests. Remote `/mcp` does not hold or touch your local `~/.cgpu` private keys.

## Secret hygiene rules

- **Do not read local key files directly.** Do not open, cat, grep, or inspect `~/.cgpu/identity.json`, `~/.cgpu/config.json`, `~/.cgpu/datasets/*.json`, or `~/.cgpu/jobs/*.json`.
- **Inspect state through CLI commands.** Use `cgpu whoami --json` to check the active account, control plane URL, and public keys, and `cgpu data list --json` to list sealed datasets and Merkle roots.
- **Do not ask users to paste API keys into chat.** Always run `cgpu login --device` and relay the browser verification URL and user code immediately so authentication happens out-of-band.

## Intent-based routing

Route directly by what the user wants to accomplish:

### 1. Get set up or onboard me

("install cgpu", "set up cgpu", "get me started", "onboard me", "sign me in")

1. Check whether `cgpu` is installed:
   ```bash
   command -v cgpu || uv tool install confidential-gpus
   ```
   The `confidential-gpus` PyPI package installs the `cgpu` command on Python 3.11 or newer (`pipx install confidential-gpus` or `pip install confidential-gpus` also work), so every command you run afterward is still `cgpu --version`, `cgpu init`, and so on.
2. Check existing local state safely without reading `~/.cgpu/` files:
   ```bash
   cgpu whoami --json
   ```
   If uninitialized, run:
   ```bash
   cgpu init --json
   ```
3. Authenticate without secrets in chat:
   ```bash
   cgpu login --device
   ```
   The moment the command prints the browser verification URL and code, relay that link to the user immediately so they can approve it before the code expires.
4. If the current directory has a training script (for example `train.py`) and sealed dataset, validate end-to-end packaging and policy signing without allocating paid nodes:
   ```bash
   cgpu run . --dry-run --json
   ```

### 2. Seal a dataset

("encrypt my dataset", "seal dataset", "prepare data for cgpu")

1. Verify the input `.jsonl` file or directory of `.jsonl` files exists.
2. Check existing datasets with `cgpu data list --json` to avoid accidental ID collisions.
3. Seal locally with `AES-256-GCM` and a SHA-256 Merkle tree:
   ```bash
   cgpu data seal <path> --dataset-id <id> --json
   ```
   Add `--no-upload` if the user wants to keep encrypted shards local under `~/.cgpu/local_blobs` for offline testing.
4. Report the `dataset_id`, `merkle_root_hex`, `manifest_uri`, `total_records`, and `shard_count`. Do not print `k_data_b64` or read the generated key file.

### 3. Launch training, RL post-training, fine-tuning, or private inference

("run training", "launch on B300", "fine-tune", "RL post-training", "deploy private inference")

- For training (`pretrain`, `rl_posttrain`, `finetune`):
  ```bash
  cgpu run <code_dir> --dataset-id <id> --gpu b300 --nodes <n> --workload <pretrain|rl_posttrain|finetune> --json
  ```
  Optional flags: `--entrypoint <file>`, `--location <region>`, `--orchestrator <cli|kubernetes|slurm>`, `--spot` or `--on-demand`, `--ttl <minutes>`, `--failover-attempts <n>`, `--wait`. Also supports expanded Blackwell CC SKUs (`8b300-cc`, `4b200-cc`, `rtx6000-cc`, `cpu-cc`).
- For private RA-TLS inference (`inference`):
  ```bash
  cgpu serve <code_dir> --gpu b300 --nodes <n> --wait --json
  cgpu infer <job_id> --prompt "..." --json
  ```
  Default Sovereign KBS URL: `https://kbs.cgpu.dev`.
- **Handling exit code `4` (`CLUSTER_QUOTA_REQUIRED`):**
  If `cgpu run` or `cgpu serve` exits with code `4` (`CLUSTER_QUOTA_REQUIRED`), the user's account does not have live B200 or B300 cluster quota assigned yet. Do not retry blindly:
  1. Run `cgpu run <code_dir> --dataset-id <id> --dry-run --json` to verify code bundling, Ed25519 policy signing, and dataset Merkle binding locally.
  2. Offer to submit a cluster capacity request immediately using `cgpu capacity request --json` (or direct them to `https://cgpu.dev/request-capacity`).

### 4. Verify security and check the 17-chip receipt

("verify my job", "check attestation", "check hardware receipt", "prove keys weren't leaked")

- When local CLI is available:
  ```bash
  cgpu verify <job_id> --json
  ```
- When running in a remote MCP session without local CLI state, call `cgpu_verify_hardware_receipt` for `<job_id>`.
- Report clearly:
  - `decision` (`RELEASED` vs `DENIED`) and `reason`
  - All 17 chips checked per node: 1 CPU (`cpu_tee_type`, `cpu_launch_measurement_hex`), 8 GPUs (`gpu_model`, `gpu_cc_mode` = `ON`, `RIM`), and 8 ConnectX-8 network cards (`PSP-AEAD`)
  - Bound digests: `code_bundle_sha256` and `dataset_merkle_root`

### 5. Monitor, pull checkpoints, or stop billing

("check status", "how much am I spending", "download weights", "kill my job", "stop billing")

- Check fleet burn, wait for job completion, and inspect job status:
  ```bash
  cgpu status --json
  cgpu status <job_id> --json
  cgpu wait <job_id> --json
  ```
- Rollback-verify and decrypt the latest checkpoint locally:
  ```bash
  cgpu checkpoint pull <job_id> -o ./model.pt --json
  ```
- Terminate one job or all active instances, wipe node memory, and confirm `$0.00/hr` burn:
  ```bash
  cgpu down <job_id> --json
  cgpu down --all --json
  ```

## References

- [CLI and MCP command reference](references/cli-and-mcp.md): Full flags, exit codes, REST endpoints, and hosted MCP tools.
- [Kubernetes and Slurm setup](references/kubernetes-and-slurm.md): `cgpu-kata-cc` RuntimeClass, Kueue gang scheduling, L4 RA-TLS passthrough, and Slurm `ResumeProgram`/`SuspendProgram` hooks.
