---
description: Request dedicated B200 or B300 cluster capacity for cgpu workloads.
---

Follow `skills/use-cgpu/SKILL.md` to submit a cluster capacity request:

1. Gather node count and GPU type (`1 B200 node (8 GPUs)`, `2 to 4 B200 nodes (16 to 32 GPUs)`, `8+ B200 nodes (64+ GPUs)`, `1 B300 node (8 GPUs)`, or `8+ B300 nodes (64+ GPUs)`), duration, preferred scheduler (`cgpu CLI`, `Kubernetes`, or `Slurm`), key management (`Passkey`, `AWS KMS`, `GCP KMS`, or `HashiCorp KMS`), and contact details (`name`, `email`, `company`).
2. Submit via `cgpu capacity request --json` (or the hosted MCP capacity request tool / `POST /v1/sales-inquiries`), or direct the user to `https://cgpu-production.up.railway.app/request-capacity`.
