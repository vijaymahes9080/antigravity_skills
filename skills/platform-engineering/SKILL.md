---
name: platform-engineering
description: >-
  Internal Developer Platform (IDP) architecture with Backstage/Port golden
  paths, Crossplane self-service infrastructure APIs, service catalog ownership
  contracts, automated maturity scorecards, DevEx flow metrics, and platform-as-a-product
  governance.
---

# Internal Developer Platforms (IDP) & Golden Paths

Platform teams fail when they build **ivory-tower ticket gates** disguised as developer portals. A 30-year platform veteran earns adoption through gravity, not mandates: make the secure, observable, cost-aware production path *ten times faster* than rolling a snowflake repo by hand—and delete platform abstractions the moment they stop removing real cognitive load.

## 1. Boundary Scope & Activation
- **Activate For**: Backstage `catalog-info.yaml` & scaffolder `template.yaml`, Crossplane XRDs/Compositions, self-service DB/queue provisioning, maturity scorecards, DevEx/DORA instrumentation, and multi-team golden paths.
- **Skip / Hand Off**: Hand off single-repo workflow YAML to `devops-ci-cd-github`, container internals to `docker-containerization`, cloud IAM/policy guardrails to `cloud-security-hardening`, and alert tuning to `site-reliability-sre`.

## 2. Veteran Mental Model: Thinnest Viable Platform (TVP)
Architect IDPs as a **layered self-service product**, not a monolithic dashboard:
- **Contract Layer**: Explicit API schemas (`XRD` / OpenAPI / template inputs) hiding cloud vendor churn behind stable developer intent (*"give me a Postgres DB with automated backups and PITR"*).
- **Golden Path Layer**: Paved roads with built-in CI, non-root containers, OTel telemetry, secret injection, and SLO templates—**opt-out with guardrails**, never rigid lock-in.
- **Feedback Layer**: Automated scorecards showing *actionable* drift (missing owner, stale CVE, unencrypted bucket) paired with one-click remediation PRs.

## 3. Production War Stories & Failure Modes
1. **The "Day-2 Orphan" Template**: Scaffolder templates that spin up a glorious repo on Day 1 with zero upgrade mechanism create 200 diverging snowflakes by Month 12. Pair every template with automated drift-PR bots (Renovate / Cruft / reusable workflows).
2. **YAML Wrappers Over YAML**: Building a leaky abstraction that mirrors every single AWS/GCP flag forces devs to learn *two* complicated APIs instead of one. Expose intent, not raw cloud plumbing.
3. **Vanity DORA Dashboards**: Turning deployment frequency into a weaponized manager leaderboard causes teams to split trivial commits and hide real failure rates. Track flow metrics strictly to spot *systemic bottlenecks* (slow reviews, flaky CI, infra wait queues).
4. **Ghost Ownership**: Catalog entries without enforced `spec.owner` + verified escalation targets turn every 3 AM incident into Slack archaeology.

## 4. 2026–2040 IDP Invariants
- **Agent-Ready Self-Service**: Expose catalog discovery, golden-path scaffolding, and scorecard queries via typed CLI/API contracts so both humans and AI agents provision compliant infra safely.
- **Ephemeral Preview Environments**: Spin up isolated per-PR environments automatically with aggressive TTL teardown to collapse staging bottlenecks and cloud waste.
- **Day-2 Lifecycle Governance**: Enforce owner, lifecycle (`experimental`/`production`/`deprecated`), data classification, and sunset dates directly in `catalog-info.yaml`.

## 5. Deep Reference Guides
- Backstage `template.yaml`, `catalog-info.yaml`, Crossplane XRDs, and scorecard schemas: [references/golden-paths-and-scorecards.md](references/golden-paths-and-scorecards.md)

## 6. Verification Gates & Commands
```bash
find . -maxdepth 4 \( -name "catalog-info.yaml" -o -name "*template*.yaml" -o -name "*xrd*.yaml" \) 2>/dev/null
```
- Validate catalog and scaffolder manifests against official JSON schemas in CI, and run a sandboxed end-to-end scaffold smoke test (including teardown) before merging golden-path changes.

## 7. Antigravity Workflow Integration
- **Pre-Design `/grill-me`**: Confirm target developer persona, Day-1 vs Day-2 upgrade path, and whether the team actually needs Backstage/Crossplane or a simpler reusable template repo first.
- **Post-Rollout `/learn`**: Capture recurring friction points from developer onboarding interviews directly into scorecard checks and `learning_proposal.md`.
- **Deep `/boost`**: Escalate when resolving Crossplane composition drift, multi-account landing-zone boundaries, or cross-org migration strategies.
- **Cross-Domain `/automatic-choose-skills`**: Chain `finops-cloud-cost-engineering` for ephemeral env budgets and `cloud-security-hardening` for workload-identity defaults.
