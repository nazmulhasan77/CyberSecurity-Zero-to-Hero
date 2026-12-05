# Cloud & Container Security Basics

## 1. Cloud Shared Responsibility Model
- **Cloud Provider (AWS/Azure/GCP)** secures **of the cloud**: physical data centers, networking hardware, hypervisors.
- **Customer (You)** secures **in the cloud**: IAM permissions, OS patching (IaaS), encryption, bucket policies, security groups, and application code.

---

## 2. IAM & Cloud Misconfigurations
- **Principle of Least Privilege**: Grant only the exact permissions (`s3:GetObject`) needed — avoid `"Action": "*", "Resource": "*"` policies.
- **Root Account Hardening**: Enable hardware/virtual MFA on root, never create access keys for root.
- **Top Cloud Risks**:
  - Publicly accessible S3 buckets / Azure Blobs exposing backups or PII.
  - Security Groups allowing `0.0.0.0/0` on `22` (SSH), `3389` (RDP), or `3306`/`5432` (databases).
  - SSRF against **Instance Metadata Service (IMDSv1)** at `http://169.254.169.254/latest/meta-data/iam/security-credentials/` — **Mitigation**: Enforce **IMDSv2** (requires session token via `PUT`).
  - Hardcoded AWS keys (`AKIA...`) committed to GitHub.

---

## 3. Docker & Kubernetes Security
- **Non-Root Containers**: Always specify a non-root `USER` in your `Dockerfile`.
- **Minimal Base Images**: Prefer `distroless` or `alpine` to reduce attack surface and CVEs.
- **Image Scanning**: Scan images in CI/CD before deployment:
  ```bash
  trivy image myapp:latest
  ```
- **Dangerous Flags to Avoid**:
  - `--privileged`: Gives the container full host kernel/device access (trivial container escape).
  - Mounting `/var/run/docker.sock`: Lets anyone inside the container control the host Docker daemon (`root` equivalent).
- **Kubernetes Hardening**: Use **RBAC**, **NetworkPolicies** (default-deny pod-to-pod traffic), and **Pod Security Standards (Restricted)**.
