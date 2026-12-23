# IaC CIS Benchmarks & OPA/Rego Policy Gates

## 1. CIS Hardened Terraform Patterns (AWS S3, KMS CMK, IMDSv2)

```hcl
# Encrypted remote state or data bucket meeting CIS AWS Benchmark controls
resource "aws_kms_key" "storage_cmk" {
  description             = "CMK for production object storage"
  enable_key_rotation     = true
  deletion_window_in_days = 30
}

resource "aws_s3_bucket" "secure_bucket" {
  bucket = "prod-audit-vault-2026"
}

resource "aws_s3_bucket_public_access_block" "secure_bucket" {
  bucket                  = aws_s3_bucket.secure_bucket.id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_server_side_encryption_configuration" "secure_bucket" {
  bucket = aws_s3_bucket.secure_bucket.id
  rule {
    apply_server_side_encryption_by_default {
      kms_master_key_id = aws_kms_key.storage_cmk.arn
      sse_algorithm     = "aws:kms"
    }
    bucket_key_enabled = true
  }
}

# EC2 Launch Template enforcing IMDSv2 and hop_limit=1 (blocks container SSRF -> node role)
resource "aws_launch_template" "eks_nodes" {
  name_prefix = "eks-hardened-"
  metadata_options {
    http_endpoint               = "enabled"
    http_tokens                 = "required"
    http_put_response_hop_limit = 1
  }
  block_device_mappings {
    device_name = "/dev/xvda"
    ebs {
      encrypted  = true
      kms_key_id = aws_kms_key.storage_cmk.arn
    }
  }
}
```

## 2. CIS Kubernetes `restricted` Workload & Default-Deny NetworkPolicy

```yaml
apiVersion: networking.k8s.io/v1
kind: NetworkPolicy
metadata:
  name: default-deny-all
  namespace: payments-prod
spec:
  podSelector: {}
  policyTypes: [Ingress, Egress]
---
# Pod securityContext matching CIS Kubernetes & Pod Security Standards (restricted)
securityContext:
  runAsNonRoot: true
  runAsUser: 65532
  seccompProfile:
    type: RuntimeDefault
containers:
  - name: api
    securityContext:
      allowPrivilegeEscalation: false
      readOnlyRootFilesystem: true
      capabilities:
        drop: ["ALL"]
```

## 3. Executable Conftest / OPA Rego Gate for Terraform Plans
Run `terraform plan -out=tfplan.binary && terraform show -json tfplan.binary > tfplan.json` then evaluate:

```rego
# policy/terraform_security.rego
package main

import rego.v1

deny contains msg if {
  some rc in input.resource_changes
  rc.type == "aws_security_group_rule"
  rc.change.after.type == "ingress"
  "0.0.0.0/0" in rc.change.after.cidr_blocks
  rc.change.after.from_port <= 22
  rc.change.after.to_port >= 22
  msg := sprintf("CIS Violation: %s exposes SSH port 22 to 0.0.0.0/0", [rc.address])
}

deny contains msg if {
  some rc in input.resource_changes
  rc.type == "aws_iam_policy"
  doc := json.unmarshal(rc.change.after.policy)
  some stmt in doc.Statement
  stmt.Effect == "Allow"
  stmt.Action == "*"
  stmt.Resource == "*"
  msg := sprintf("IAM Violation: %s grants wildcard Action:* on Resource:*", [rc.address])
}
```

Verify in CI:
```bash
conftest test tfplan.json --policy policy/
trivy config . --severity CRITICAL,HIGH --exit-code 1
```
