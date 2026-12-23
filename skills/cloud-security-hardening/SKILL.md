---
name: cloud-security-hardening
description: Cloud security posture management (CSPM), CIS AWS/GCP/Kubernetes benchmarks, OIDC workload identity federation, OpenBao/HashiCorp Vault dynamic secrets, IAM privilege-graph hardening, and IaC policy-as-code gates.
---

# Cloud Security Posture, Workload Identity & IaC Hardening

Long-lived IAM access keys and permissive Terraform modules turn a minor container exploit into full account takeover. Modern cloud defense treats workload identity as the perimeter, replaces static secrets with short-lived dynamic leases, and blocks misconfigured Infrastructure-as-Code before `terraform apply` ever touches production.

## 1. Activation Scope & Cross-Skill Handoffs
- **Activate for**: IAM least-privilege refactoring, OIDC/IRSA/Workload Identity setup, OpenBao or AWS Secrets Manager dynamic secret rotation, CIS Benchmarks (AWS, GCP, EKS, Kubernetes), KMS encryption, VPC/egress segmentation, and IaC policy-as-code (`trivy`, `checkov`, OPA/Rego).
- **Delegate via `/automatic-choose-skills`**:
  - Source-code injection/SSRF flaws inside app workloads -> `appsec-owasp-audit`
  - Non-root/distroless container image hardening -> `docker-containerization`
  - GitHub Actions OIDC runner & workflow SHA pinning -> `devops-ci-cd-github`
  - Post-quantum TLS & KMS key lifecycle planning -> `quantum-computing-readiness`
- **Out of scope**: Pure application UI styling, local SQLite dev databases without cloud IAM/infra, or unauthenticated external scanning.

## 2. Production War Stories & Non-Obvious Failure Modes
- **The `iam:PassRole` + `ec2:RunInstances` Escalation Ladder**: An engineer granted a CI deploy role `"Effect": "Allow", "Action": ["ec2:RunInstances", "iam:PassRole"], "Resource": "*"` while blocking `iam:CreateUser`. An attacker who popped the CI runner spawned a micro EC2 instance attached to an existing `AdminRole` instance profile and queried IMDS for administrator tokens. Restrict `iam:PassRole` with explicit ARN lists and `iam:PassedToService` conditions.
- **IMDSv1 SSRF Harvest from a Single Webhook**: A Kubernetes pod running an unauthenticated SSRF bug fetched `http://169.254.169.254/latest/meta-data/iam/security-credentials/`, harvesting the EKS node role that had `s3:*` across all buckets. Enforce **IMDSv2** (`http_tokens = "required"`, `http_put_response_hop_limit = 1`) on every launch template so container namespaces cannot reach host metadata, and move pods to EKS Pod Identity / IRSA.
- **Leaked Secrets Inside Remote `.tfstate` JSON**: Storing DB passwords or TLS private keys in Terraform `resource` attributes writes them in **cleartext** inside `terraform.tfstate`—even when marked `sensitive = true`. Encrypt remote state buckets with Customer-Managed KMS keys (CMK), block public access, restrict state-bucket reads to break-glass/CI roles, and generate runtime DB credentials dynamically inside **OpenBao** (the Linux Foundation open-source Vault fork) or AWS Secrets Manager.

## 3. Core Mental Model: Privilege-Graph Blast-Radius Containment
Evaluate cloud permissions as a **directed attack graph**, not isolated JSON statements:
1. **Eliminate Static Credentials**: Replace every `AKIA...` key, GCP JSON keyfile, and long-lived DB password with OIDC workload federation and dynamic short-lived leases (TTL 15m–1h).
2. **Bind Identity to Cryptographic Provenance**: Pin trust policies to exact OIDC `sub` claims (repo + branch/environment) and Kubernetes `namespace:serviceaccount` tuples.
3. **Segment Blast Radius by Account & VPC**: Separate prod, staging, and shared-security accounts/projects; enforce `NetworkPolicy` default-deny and private VPC endpoints so a compromised pod cannot pivot laterally or exfiltrate over open internet egress.
4. **Verify Before Revoking**: Query CloudTrail / IAM Access Analyzer (`LastAccessed`) before tightening legacy production roles so least-privilege rollouts never cause self-inflicted outages.

## 4. Real-Time Assessment & Hardening Workflow

### Step 1: Probe Active Cloud Context & Run Non-Destructive IaC Scans
```bash
aws sts get-caller-identity 2>/dev/null; terraform version 2>/dev/null; kubectl config current-context 2>/dev/null
trivy config . --severity HIGH,CRITICAL
checkov -d . --framework terraform,kubernetes --compact
```
Verify current CIS AWS/Kubernetes Benchmark versions and provider deprecations with `search_web` before writing remediation diffs.

### Step 2: Enforce Workload Identity & Least-Privilege IAM
Replace static keys with OIDC federation and scope IAM policies to exact resource ARNs, `aws:SecureTransport`, and `iam:PassedToService`. See [Workload Identity & OpenBao Architecture](references/workload-identity-and-openbao.md).

### Step 3: Lock Storage, KMS Encryption, IMDSv2 & Network Policies
- Require `block_public_acls`, `block_public_policy`, `ignore_public_acls`, `restrict_public_buckets`, and CMK KMS encryption on all object stores and remote state backends.
- Eliminate `0.0.0.0/0` ingress on SSH (`22`), RDP (`3389`), and database ports; route operator access through AWS SSM Session Manager or identity-aware proxies.
- Enforce Kubernetes Pod Security Standards (`restricted` profile: `runAsNonRoot: true`, `allowPrivilegeEscalation: false`, `capabilities.drop: ["ALL"]`, `readOnlyRootFilesystem: true`).

### Step 4: Automate Policy-as-Code CI Gates
Block insecure Terraform/Kubernetes PRs automatically with `trivy config --exit-code 1` and OPA/Conftest Rego policies documented in [IaC CIS Benchmarks & OPA Policy Gates](references/iac-cis-and-opa-policies.md).

## 5. Deep Reference Guides
- [Workload Identity & OpenBao Architecture](references/workload-identity-and-openbao.md) — OIDC subject-claim pinning, EKS IRSA / Pod Identity, GCP Workload Identity, OpenBao Kubernetes auth + Raft HA + KMS auto-unseal, and External Secrets Operator (ESO).
- [IaC CIS Benchmarks & OPA Policy Gates](references/iac-cis-and-opa-policies.md) — Hardened Terraform S3/IMDSv2/KMS modules, Kubernetes `restricted` Pod Security & `NetworkPolicy` templates, and executable Conftest/OPA Rego rules.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`)
- **`/grill-me` (Pre-Hardening Interrogation)**: Clarify one constraint at a time with a recommended default: (1) cloud & secret broker stack (OpenBao + External Secrets Operator vs AWS Secrets Manager + EKS Pod Identity)? (2) blast-radius boundary (multi-account AWS Organizations vs single-account VPC/namespace isolation)? (3) egress posture (NAT/egress firewall allowlist vs VPC endpoints only)? (4) CI enforcement mode (advisory PR comment vs blocking `exit-code 1`)?
- **`/boost` (Deep Blast-Radius Escalation)**: Trigger `/boost` when untangling transitive cross-account IAM `AssumeRole` chains, multi-cluster service-mesh mTLS trust domains, or zero-downtime rotation of live KMS/root keys.
- **`/learn` (Post-Incident Guardrail Capture)**: After resolving a drift or over-privileged policy incident, codify the exact bad pattern into a Conftest/OPA Rego rule in `policy/` so CI rejects the misconfiguration permanently.

## 7. Verification Gates & 2026–2040 Invariants
- **Verification Gate**:
  1. `terraform validate` and `trivy config . --severity CRITICAL,HIGH --exit-code 1` pass cleanly.
  2. Zero static cloud access keys in Git, `.env`, or CI variables; all workload roles authenticate via OIDC/IRSA/Workload Identity with pinned `sub` claims.
  3. IMDSv2 enforced (`http_put_response_hop_limit = 1`), zero `0.0.0.0/0` admin ports, and audit logs (`CloudTrail` / OpenBao audit device) stream to immutable encrypted storage.
- **2026–2040 Invariants**: Ephemeral OIDC workload identities and SPIFFE/SPIRE cryptographic SVIDs replace static API keys; open-governance OpenBao + External Secrets Operator decouples apps from vendor lock-in; declarative OPA/Rego admission gates prevent misconfigurations before cloud APIs ever execute them.
