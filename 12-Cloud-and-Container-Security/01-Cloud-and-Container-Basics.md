# Cloud & Container Security Basics

## Cloud Security (AWS / Azure / GCP)
- **Shared Responsibility Model**: Cloud provider secures *the cloud* (physical, hypervisor); you secure *in the cloud* (IAM, data, configs).
- **IAM (Identity & Access Management)**: Enforce **Least Privilege**, MFA on root/admin accounts, and avoid hardcoded access keys.
- **Common Misconfigurations**:
  - Publicly readable S3 buckets / Storage blobs.
  - Overly permissive Security Groups (`0.0.0.0/0` on SSH/RDP).
  - Unencrypted databases or exposed metadata endpoints (`169.254.169.254`).

## Container & Docker Security
- Never run containers as `root` (`USER nonroot` in `Dockerfile`).
- Use minimal base images (`alpine`, `distroless`) and scan images with **Trivy** (`trivy image <name>`).
- Avoid `--privileged` mode and mounting `/var/run/docker.sock` inside untrusted containers.
