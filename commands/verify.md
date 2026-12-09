---
description: Verify the 17 chip signatures and hardware trust receipt for a cgpu job.
---

Follow `skills/use-cgpu/SKILL.md` to verify hardware attestation for a job:

1. If a `job_id` was provided in `$ARGUMENTS`, run `cgpu verify <job_id> --json` (or call `cgpu_verify_hardware_receipt` via MCP when running without local CLI access).
2. If no `job_id` was provided, run `cgpu status --json` to list recent jobs and ask which job to verify.
3. Report the `decision` (`RELEASED` or `DENIED`), `cpu_tee_type`, `cpu_launch_measurement_hex`, `gpu_model`, `gpu_cc_mode`, `code_bundle_sha256`, and `dataset_merkle_root`.
