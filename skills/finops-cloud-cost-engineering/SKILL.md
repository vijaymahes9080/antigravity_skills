---
name: finops-cloud-cost-engineering
description: Cloud financial operations (FinOps), FOCUS framework compliance, compute rightsizing, Reserved/Spot Instance optimization, storage tiering, architectural unit cost economics, and real-time anomaly alerting.
---

# Master FinOps & Cloud Cost Optimization Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Cloud Financial Operations (FinOps) & Platform Economics
- **Target Roles**: FinOps Practitioner, Cloud Cost Optimization Engineer, SRE Financial Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "finops", "cloud cost optimization", "reduce aws bill", "focus specification", "rightsizing compute", "spot instances", "reserved instance coverage", "storage tiering", "unit cost economics", "cost anomaly alerting".
- **Contextual Inferences**: Auditing cloud spend, reducing Kubernetes cluster costs, designing low-OpEx architectures.
- **Chained Predecessors**: `site-reliability-sre`, `cloud-security-hardening`, `docker-containerization`.
- **Explicit Exclusions**:
  - Do NOT use for application bugfixing unrelated to cloud resource allocation, or visual UI design.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Cloud Probe, IaC & Spend Discovery (FOCUS Framework)
- Probe active cloud/cost CLI tooling, locate Terraform/Helm/Kustomize manifests non-destructively, and normalize billing data to FOCUS (`BilledCost`, `EffectiveCost`, `ResourceId`, `ServiceName`):
  ```bash
  aws sts get-caller-identity 2>/dev/null; infracost --version 2>/dev/null
  find . -name "*.tf" -o -name "kustomization.yaml" -o -name "*values*.yaml" 2>/dev/null
  ```
- Use `search_web` to verify current AWS/GCP/Azure instance pricing, Graviton/ARM generational savings, and FOCUS specification updates.

### Step 2: Rightsizing, Commitments & Storage Tiering
- **Zombie Cleanup**: Flag unattached EBS volumes, idle load balancers, and orphaned snapshots.
- **Compute Rightsizing**: Down-scale instances with <15% average CPU; calibrate K8s `requests`/`limits`.
- **Commitment & Spot**: Cover steady-state baseline with Compute Savings Plans / RIs; move stateless batch/CI workers to Spot/Preemptible with graceful termination hooks.
- **Storage Lifecycle**: Transition S3/GCS objects: Standard → IA (30d) → Glacier Flexible (90d) → Deep Archive (180d).

### Step 3: CI/CD Cost Guardrails (Infracost)
```yaml
name: Cloud Cost Guardrail
on: [pull_request]
jobs:
  infracost:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: infracost/actions/setup@v3
        with:
          api-key: ${{ secrets.INFRACOST_API_KEY }}
      - run: infracost breakdown --path=. --format=json --out-file=/tmp/infracost-base.json
      - run: |
          infracost comment github --path=/tmp/infracost-base.json \
            --repo=$GITHUB_REPOSITORY --github-token=${{ secrets.GITHUB_TOKEN }} \
            --pull-request=${{ github.event.pull_request.number }} --behavior=update
```

## 4. Efficiency, Effectiveness & Creativity
- **Unit Cost Economics**: Track Cost per Active User, Cost per API Call, or Cost per Query alongside raw monthly spend so growth isn't mistaken for waste.
- **Peak-Safe Downgrades**: Never downgrade production database instances during peak traffic hours.

## 5. Verification Gates & Quality Standards
- **Stability Gate**: Rightsized Kubernetes pods pass peak synthetic load with zero `OOMKill` events.
- **CI Gate**: Automated Infracost PR check active in repository.
- **Savings Gate**: Concrete dollar savings ledger (`finops_remediation_ledger.md`) + unit cost KPI established.

## 6. Anti-Patterns & Edge Cases
- **Spot Without Interruption Handling**: Running stateful/non-idempotent workloads on Spot without AWS Node Termination Handler or pre-drain hooks.
- **Unprotected CUR Buckets**: Leaving Cost and Usage Reports (containing business metrics and ARNs) in publicly readable buckets.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Unit Economics First**: Track cloud spend *per customer, request, or job* rather than raw monthly bills—growth spending is healthy; runaway waste is not.
- **Rightsize Before Committing**: Eliminate zombie resources, tune autoscaling/storage tiering, and cache expensive compute *before* locking in Reserved/Savings commitments.
- **Real-Time Anomaly Alerts**: Catch runaway loops, misconfigured retries, or egress spikes within minutes instead of reading a shock invoice 30 days later.
