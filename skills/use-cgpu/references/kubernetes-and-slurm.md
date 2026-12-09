# Kubernetes and Slurm Reference

## Kubernetes (`cgpu-kata-cc`)

Kubernetes clusters run confidential pods using Kata Containers (`runtimeClassName: cgpu-kata-cc`, handler `kata-qemu-nvidia-gpu-snp`) and Kueue gang scheduling (`kueue.x-k8s.io/queue-name: cgpu-gang-queue`).

Key invariants:
- No decryption keys in `etcd` or Kubernetes `Secret` objects. Pods receive only dataset manifest URI, expected cryptographic hashes, `kbs_url`, and an opaque callback token (`CGPU_JOB_TOKEN`).
- Working files stay in memory under `/dev/shm/cgpu` backed by `emptyDir: { medium: Memory }`.
- Private inference `Service` uses Layer 4 passthrough (`service.beta.kubernetes.io/tls-passthrough: "true"`) on port `8443` so RA-TLS terminates inside the verified node.
- See `deploy/k8s/confidential_job.yaml` in the repository for the reference manifest.

## Slurm

Slurm clusters provision a fresh dedicated confidential VM per job allocation using `ResumeProgram` and `SuspendProgram` hooks in `slurm.conf` pointing to `deploy/slurm/` (`cgpu-hostd` over mutual TLS).

- Submit via CLI: `cgpu run ./train --orchestrator slurm --gpu b300 --nodes 8 --json`.
- `ResumeProgram` boots a clean confidential VM with `AMD SEV-SNP` or `Intel TDX` and NVIDIA `CC-ON` + `PPCIE`.
- The Slurm SPANK plugin checks the Ed25519 signature on `JobPolicy` before starting ranks.
- `SuspendProgram` destroys the VM, triggers a PCIe Function-Level Reset (`FLR`), wipes GPU memory (HBM3e), and clears `/dev/shm`.
