# Golden Paths, Backstage Contracts & Maturity Scorecards

## 1. Minimum Viable `catalog-info.yaml`
```yaml
apiVersion: backstage.io/v1alpha1
kind: Component
metadata:
  name: orders-api
  annotations:
    github.com/project-slug: my-org/orders-api
spec:
  type: service
  lifecycle: production
  owner: team-checkout
  system: commerce-core
```

## 2. Production Scorecard Tiers
| Tier | Gate Criteria |
| :--- | :--- |
| **Bronze (Safe)** | Valid `spec.owner`, branch protection, secret scanning, automated CI tests |
| **Silver (Observable)** | Structured logs, OTel traces, availability/latency SLIs, runbook link |
| **Gold (Resilient)** | Multi-window burn-rate alerts, tested rollback, SBOM/provenance, chaos/DR drill < 6m |

## 3. Anti-Snowflake Day-2 Rule
- Never copy-paste CI YAML or Dockerfiles into 50 service repos without an update mechanism.
- Use `workflow_call` reusable workflows + automated PR sync bots so Golden Paths stay evergreen years after scaffolding.
