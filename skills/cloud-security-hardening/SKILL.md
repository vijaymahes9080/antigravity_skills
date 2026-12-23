---
name: cloud-security-hardening
description: Cloud security posture management (CSPM), CIS benchmarks, IAM least-privilege policies, secret management with HashiCorp Vault/AWS Secrets Manager, and infrastructure-as-code hardening.
---

# Master Cloud Infrastructure Security & IAM Hardening

## 1. Intended Role & Domain
- **Primary Domain**: Cybersecurity & Cloud Infrastructure Engineering
- **Target Roles**: Cloud Security Engineer, DevSecOps Architect, Infrastructure Automation Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "cloud security", "iam hardening", "least privilege aws", "cis benchmark", "secret management vault", "terraform security scan", "cspm".
- **Contextual Inferences**: IaC repositories (Terraform, OpenTofu, CloudFormation, Pulumi, Kubernetes manifests), multi-cloud IAM policy reviews.
- **Chained Predecessors**: `appsec-owasp-audit`, `task-decomposition`.
- **Explicit Exclusions**:
  - Do NOT use for application-level UI design, client-side styling, or local-only SQLite databases with no cloud infrastructure.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Environment Probe & Non-Destructive IaC Static Security Scan
- Probe active cloud/IaC tooling and run Checkov or Trivy across Terraform/Kubernetes manifests to establish a baseline:
  ```bash
  aws sts get-caller-identity 2>/dev/null; terraform version 2>/dev/null
  checkov -d . --framework terraform 2>/dev/null || trivy config . 2>/dev/null || echo "Run manual IaC audit"
  ```
- Use `search_web` to verify the latest CIS Benchmark version, AWS/GCP/Azure managed policy deprecations, and recent IaC provider CVEs.

### Step 2: IAM Least-Privilege & Workload Identity
- Eliminate `Action: "*"` and `Resource: "*"` wildcards; scope actions to specific ARNs and conditions.
- Replace long-lived static access keys with IRSA (EKS), Workload Identity (GKE), or OIDC federation:
  ```json
  {
    "Version": "2012-10-17",
    "Statement": [
      {
        "Sid": "AllowSpecificS3BucketReadWrite",
        "Effect": "Allow",
        "Action": ["s3:GetObject", "s3:PutObject", "s3:ListBucket"],
        "Resource": [
          "arn:aws:s3:::production-app-assets-2026",
          "arn:aws:s3:::production-app-assets-2026/*"
        ],
        "Condition": {
          "Bool": { "aws:SecureTransport": "true" }
        }
      }
    ]
  }
  ```

### Step 3: Storage, Encryption & Network Segmentation
- Enforce Customer-Managed Keys (CMK) via KMS for all S3/GCS buckets, EBS volumes, and RDS instances.
- Block public access (`block_public_acls = true`, `block_public_policy = true`) and enforce TLS (`aws:SecureTransport`).
- Remove `0.0.0.0/0` ingress on management ports (SSH 22, RDP 3389); use SSM Session Manager or Bastion/Tailscale.

### Step 4: Dynamic Secret Management
- Migrate static secrets out of `.env` and Terraform variables into HashiCorp Vault or AWS Secrets Manager with automated rotation.

## 4. Efficiency, Effectiveness & Creativity
- **CloudTrail-Driven Policy Tightening**: Before revoking production IAM permissions, query CloudTrail / IAM Access Analyzer to confirm active API usage and prevent service outages.
- **Policy-as-Code Gates**: Embed `trivy config --severity CRITICAL,HIGH --exit-code 1` in CI/CD PR checks so insecure IaC never merges.

## 5. Verification Gates & Quality Standards
- **IaC Validation Gate**:
  ```bash
  terraform validate
  trivy config ./terraform/ --severity CRITICAL,HIGH
  ```
- **CIS Compliance Gate**: Zero critical/high misconfigurations; all storage encrypted at rest and in transit; zero public management ports.

## 6. Anti-Patterns & Edge Cases
- **Plaintext Secrets in State**: Never commit `.tfstate`, `.aws/credentials`, or unencrypted secrets to Git; use remote encrypted state backends (S3 + DynamoDB lock + KMS).
- **`AccessDeniedException` After Hardening**: Inspect CloudTrail event logs for the exact missing API action and add it surgically rather than reverting to `*`.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Identity Is the New Perimeter**: Replace long-lived static keys with short-lived workload identities/OIDC, enforce least-privilege IAM, and isolate prod/staging accounts cleanly.
- **Secure by Default IaC**: Encrypt at rest/in transit, lock down public egress/ingress, centralize immutable audit logs, and enforce policy-as-code in CI before apply.
- **Blast-Radius Thinking**: Assume any single workload can be compromised—segment networks and secrets so containment is automatic.
