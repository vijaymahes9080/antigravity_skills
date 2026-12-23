# Workload Identity Federation & OpenBao Secrets Architecture

## 1. OIDC Subject-Claim Pinning (Preventing Cross-Repo Role Hijack)
A common fatal mistake in GitHub-to-AWS/GCP OIDC trust policies is matching `token.actions.githubusercontent.com:sub` with `"repo:my-org/*"`—allowing *any* forked PR or sandbox repo in the org to assume production deploy roles. Always pin exact repository, environment, or branch refs:

```hcl
# Terraform: Hardened GitHub OIDC Trust Policy for Production Deploy Role
data "aws_iam_policy_document" "github_deploy_assume" {
  statement {
    effect  = "Allow"
    actions = ["sts:AssumeRoleWithWebIdentity"]

    principals {
      type        = "Federated"
      identifiers = [aws_iam_openid_connect_provider.github.arn]
    }

    condition {
      test     = "StringEquals"
      variable = "token.actions.githubusercontent.com:aud"
      values   = ["sts.amazonaws.com"]
    }

    # Exact environment + repo match; blocks PR forks and feature branches
    condition {
      test     = "StringEquals"
      variable = "token.actions.githubusercontent.com:sub"
      values   = ["repo:my-org/payments-api:environment:production"]
    }
  }
}
```

## 2. Guarded `iam:PassRole` + Explicit Scoped IAM Policy
Never pair `iam:PassRole` with `Resource: "*"`. Restrict both the passable role ARN and target AWS service:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "ScopedS3BucketAccess",
      "Effect": "Allow",
      "Action": ["s3:GetObject", "s3:PutObject", "s3:ListBucket"],
      "Resource": [
        "arn:aws:s3:::prod-ledger-artifacts",
        "arn:aws:s3:::prod-ledger-artifacts/*"
      ],
      "Condition": {
        "Bool": { "aws:SecureTransport": "true" }
      }
    },
    {
      "Sid": "RestrictedPassRoleToECS",
      "Effect": "Allow",
      "Action": "iam:PassRole",
      "Resource": "arn:aws:iam::123456789012:role/ecs-payments-task-role",
      "Condition": {
        "StringEquals": { "iam:PassedToService": "ecs-tasks.amazonaws.com" }
      }
    }
  ]
}
```

## 3. OpenBao (Linux Foundation Vault Fork) + External Secrets Operator (ESO)
Following HashiCorp's BSL shift, **OpenBao** provides open-source Apache/MPL-licensed dynamic secret brokering with Raft HA, AWS/GCP KMS auto-unseal, and native Kubernetes projected ServiceAccount authentication.

### OpenBao Kubernetes Auth & Dynamic Postgres Lease Setup
```bash
# 1. Enable Kubernetes auth method using projected ServiceAccount tokens
bao auth enable kubernetes
bao write auth/kubernetes/config \
  kubernetes_host="https://kubernetes.default.svc"

# 2. Bind a specific namespace + ServiceAccount to a narrow read-only policy
bao policy write payments-read - <<'EOF'
path "database/creds/payments-rw" {
  capabilities = ["read"]
}
EOF

bao write auth/kubernetes/role/payments-api \
  bound_service_account_names=payments-sa \
  bound_service_account_namespaces=payments-prod \
  policies=payments-read \
  ttl=15m max_ttl=1h

# 3. Enable immutable audit logging (sensitive payloads HMAC-hashed automatically)
bao audit enable file file_path=/bao/audit/audit.log
```

### External Secrets Operator (ESO) Syncing Dynamic Leases
Decouple app code from OpenBao SDKs via ESO `SecretStore` + `ExternalSecret` inside the workload's namespace, ensuring zero static secrets live in Git or Helm values.
