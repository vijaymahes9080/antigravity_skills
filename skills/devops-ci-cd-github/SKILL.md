---
name: devops-ci-cd-github
description: >-
  Production GitHub Actions CI/CD engineering with SHA-pinned supply-chain
  hardening, OIDC keyless cloud auth, SLSA v1.0 provenance attestations,
  monorepo path-filtered matrices, immutable artifact promotion, and
  zero-downtime rollback pipelines.
---

# GitHub Actions CI/CD & Supply-Chain Delivery

Pipelines rarely betray teams because someone mistyped a YAML key—they fail during a high-stakes hotfix because a mutable `@v4` action tag got hijacked upstream, a `pull_request_target` workflow leaked production secrets to a fork PR, or a deploy job rebuilt a *different* artifact for staging and prod instead of promoting the exact signed digest.

## 1. Boundary Scope & Activation
- **Activate For**: `.github/workflows/*.yml`, reusable workflows, composite actions, matrix builds, GHCR/container publishing, OIDC federation, artifact attestations, and progressive deployment gates.
- **Skip / Hand Off**: Hand off Dockerfile multi-stage tuning to `docker-containerization`, SemVer/changelog tagging to `git-release-prep`, IDP/Backstage scaffolding to `platform-engineering`, and SLO alerting to `site-reliability-sre`.

## 2. Veteran Mental Model: Build Once, Sign Once, Promote Immutable Digests
Treat CI/CD as a **cryptographic conveyor belt**, never a pile of shell scripts:
- **Fast Fail Funnel**: Run `<15s` lint/type/secret checks → parallel unit/contract tests → expensive builds/E2E → provenance signing → digest promotion (`sha256:...`).
- **Two-Layer Trust Boundary**: Untrusted PR code executes with `permissions: contents: read` and zero write secrets; signing/deploy jobs live in protected Environments with required reviewers or OIDC subject claims (`repo:org/repo:environment:prod`).
- **Zero-Rebuild Promotion**: Staging and production consume the *exact same immutable digest* verified via attestations—never re-run `npm install` or `docker build` at release time.

## 3. Production War Stories & Failure Modes
1. **`pull_request_target` Secret Exfiltration**: Running `actions/checkout` on `github.event.pull_request.head.sha` inside a `pull_request_target` workflow grants an attacker's fork full access to repository secrets and write tokens.
2. **Script Injection via `${{ github.event.issue.title }}`**: Interpolating untrusted GitHub context expressions straight into `run:` shell commands allows arbitrary shell execution. Always pass them through `env:` variables and quote `"$VAR"`.
3. **Cache Poisoning & Cross-Branch Thrashing**: Writing caches from untrusted PR branches or omitting a manual `v1-` prefix turns dependency caches into silent corruption vectors.
4. **Infinite Artifact Bills & Ghost Runners**: Forgetting `concurrency.cancel-in-progress: true` on PRs and leaving `retention-days` at 90d silently burns thousands of runner minutes and storage gigabytes.

## 4. 2026–2040 CI/CD Invariants & Reusable Pattern
- **Full Commit-SHA Pinning** with Renovate/Dependabot version comments (never floating `@main` or `@v4`).
- **OIDC Keyless Federation + SLSA v1.0 Provenance**: Issue short-lived cloud tokens via `id-token: write` and emit signed attestations via `actions/attest-build-provenance`.
- **Reusable Golden Workflows (`workflow_call`)**: Centralize security/test/release contracts once so policy upgrades propagate across every repo automatically.

```yaml
name: CI
on:
  push: { branches: [main] }
  pull_request: { branches: [main], paths-ignore: ['**.md'] }

permissions:
  contents: read

concurrency:
  group: ${{ github.workflow }}-${{ github.ref }}
  cancel-in-progress: ${{ github.event_name == 'pull_request' }}

jobs:
  verify:
    runs-on: ubuntu-24.04
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2
        with: { persist-credentials: false }
      - uses: actions/setup-node@39370e3970a6d050c480ffad4ff0ed4d3fdee5af # v4.1.0
        with: { node-version: 22, cache: npm }
      - run: npm ci && npm run lint && npm test
```

## 5. Deep Reference Guides
- Supply-chain hardening, `workflow_call` contracts, OIDC subject claims & SLSA attestations: [references/supply-chain-and-oidc.md](references/supply-chain-and-oidc.md)

## 6. Verification Gates & Commands
```bash
actionlint .github/workflows/*.yml
gh workflow list && gh run list --limit 5
```
- **Pass Criteria**: Zero `actionlint` errors, top-level `permissions: contents: read`, full-SHA action pins, `timeout-minutes` on every job, and green dry-run or PR check via `gh run view --log-failed` verification.

## 7. Antigravity Workflow Integration
- **Pre-Flight `/grill-me`**: Confirm monorepo vs. single-repo trigger paths, deployment environment gates (staging/prod), and cloud OIDC provider before authoring YAML.
- **Post-Incident `/learn`**: Record any flaky runner image change, cache-key regression, or permission-scope trap in `learning_proposal.md` or workflow comments.
- **Deep `/boost`**: Escalate when debugging cross-repo OIDC trust policies, matrix deadlocks, or supply-chain attestation verification failures.
- **Cross-Domain `/automatic-choose-skills`**: Delegate container layers to `docker-containerization`, IaC/IAM policies to `cloud-security-hardening`, and E2E suites to `testing-playwright-browser-automation`.
