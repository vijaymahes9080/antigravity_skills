---
name: finops-cloud-cost-engineering
description: >-
  Cloud financial operations (FinOps), FOCUS 1.1/1.2+ billing normalization, AI/GPU and
  token unit-cost economics, compute rightsizing, Reserved/Savings Plan and Spot
  orchestration, egress/NAT trap elimination, storage tiering, and real-time cost anomaly
  guardrails. Use when auditing cloud bills, curbing Kubernetes/GPU spend, or embedding
  Infracost CI gates; do not use for application logic debugging unrelated to resource allocation.
---

# FinOps & Cloud Cost Engineering

## 1. Mental Model: The Cost-to-Value Causal Chain

Raw monthly cloud invoices lie because they conflate **healthy customer growth** with **silent architectural waste**. Treat every dollar of infrastructure spend as a causal chain:

$$\text{User Action / Agent Turn} \longrightarrow \text{Consumed Unit (vCPU-hr, GPU-hr, GB Egress, 1M Tokens)} \longrightarrow \text{EffectiveCost (Amortized)} \longrightarrow \text{Unit Margin}$$

When `EffectiveCost / BusinessUnit` climbs while traffic is flat, you have an architectural leak. Normalize multi-cloud, Kubernetes, and LLM billing into the **FinOps Open Cost and Usage Specification (FOCUS 1.1/1.2+)**—using `EffectiveCost` (amortized commitments + discounts) rather than `BilledCost` (cash-basis invoice spikes) and `ConsumedQuantity`/`ConsumedUnit` (harmonizing GPU-hours and cached/uncached model tokens alongside traditional compute).

See [FOCUS Normalization & AI Unit Economics](references/focus-and-unit-economics.md) for DuckDB/SQL queries and split-cost allocation patterns, and [Cloud Waste, Egress & Commitment Traps](references/cloud-waste-and-egress-traps.md) for NAT/egress remediation and commitment sequencing.

---

## 2. Production Failure Modes (30-Year Veteran War Stories)

1. **The NAT Gateway & Cross-AZ Egress Hairpin**: A data pipeline pulling 40 TB/month from S3 or container registries through a NAT Gateway inside a private subnet pays `$0.045/GB` data processing *plus* `$0.09/GB` internet egress or `$0.02/GB` cross-AZ round-trip—often exceeding the EC2 compute bill 3x. Always route S3/DynamoDB/ACR/GCS via **VPC Gateway Endpoints** or PrivateLink inside the same Availability Zone.
2. **Idle GPU & Un-Batched Inference Bleed**: An H100 node running at 8% SM utilization for ad-hoc Jupyter notebooks or un-batched single-request inference burns `$7–$12+` per GPU-hour (`$5,000–$8,600/month` per GPU). Enforce auto-suspend idle timeouts (`<=15m`), MIG/time-slicing for dev pods, continuous batching (`vLLM`/TensorRT-LLM), and Spot/preemptible fallback for training checkpoints.
3. **Agentic Retry & Uncached Context Token Storms**: Per-token LLM prices have compressed, yet total AI spend explodes when recursive agent loops replay uncached 100k-token system prompts or retry `429`/`500` errors without jittered exponential backoff and circuit breakers. Track `ModelId` + cached vs. uncached token ratios per workflow in FOCUS 1.2+.
4. **Locking Commitments Before Rightsizing**: Purchasing 3-year All-Upfront RIs or Compute Savings Plans *before* cleaning zombie EBS `gp2`->`gp3` volumes, downsizing `<15%` CPU nodes, and migrating x86 fleets to Graviton4/Cobalt ARM locks in 36 months of architectural bloat. **Sequence: Eliminate -> Rightsize -> Architect (ARM/Spot) -> Commit.**
5. **Kubernetes Over-Provisioned Requests Causing Fake Density**: Teams set `requests.cpu: 4000m` for pods peaking at `350m`, blocking cluster autoscaler bin-packing while leaving 85% of node capacity stranded. Conversely, setting `limits.memory` below RSS spikes triggers `OOMKill` cascades during traffic bursts.

---

## 3. Diagnostic & Remediation Workflow

### Phase A: Non-Destructive Spend & IaC Probe
Probe active credentials, Terraform/Helm manifests, and FOCUS exports before proposing changes:
```powershell
aws sts get-caller-identity 2>$null; gcloud config list --format="value(core.project)" 2>$null
infracost --version 2>$null
Get-ChildItem -Recurse -Include *.tf,kustomization.yaml,*values*.yaml -ErrorAction SilentlyContinue | Select-Object -First 30 FullName
```
Check current regional Graviton/Spot ratios, S3/GCS storage pricing tiers, or FOCUS 1.2+ column updates via `search_web` before locking numbers into a ledger.

### Phase B: Four-Pass Cost Compression
1. **Zombie Sweep (Zero Risk, Instant Savings)**: Delete unattached EBS/PersistentDisks older than 14 days (snapshot first), release unassociated Elastic IPs, purge orphaned NAT gateways, and expire stale ECR/GAR container image tags.
2. **Data-Path & Storage Hygiene**: Migrate EBS `gp2` to `gp3` (20% baseline drop + decoupled IOPS), add VPC Gateway Endpoints for object storage, and apply S3 Lifecycle policies (`Standard -> Standard-IA @ 30d -> Glacier Instant/Flexible @ 90d -> Deep Archive @ 180d`, skipping files `<128 KB` where transition fees exceed storage savings).
3. **Compute & Kubernetes Bin-Packing**: Rightsize workloads from 95th-percentile 30-day metrics (never peak-day averages), split CPU `requests` from burst headroom, shift stateless batch/CI runners to Spot with `SIGTERM` pre-drain hooks (`120s` interruption window), and benchmark ARM64/Graviton4 nodes.
4. **Commitment Coverage Tuning**: Cover only the post-optimization **base-load trough** (typically 60–75% of steady-state compute) with 1-year Compute Savings Plans or Flexible CUDs, keeping 25–40% elastic headroom for Spot and autoscaling.

### Phase C: CI/CD Preventive Cost Gate (Infracost)
Block runaway Terraform PRs before `apply` by posting a diff comment on every pull request:
```yaml
name: Infracost PR Guardrail
on:
  pull_request:
    paths: ["**/*.tf", "**/*.tfvars", "**/terragrunt.hcl"]
jobs:
  infracost:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: infracost/actions/setup@v3
        with:
          api-key: ${{ secrets.INFRACOST_API_KEY }}
      - run: infracost breakdown --path=. --format=json --out-file=/tmp/infracost.json
      - run: |
          infracost comment github --path=/tmp/infracost.json \
            --repo=$GITHUB_REPOSITORY --github-token=${{ secrets.GITHUB_TOKEN }} \
            --pull-request=${{ github.event.pull_request.number }} --behavior=update
```

---

## 4. Verification Gates & Quantitative Invariants

- **Reliability Invariant**: Rightsized Kubernetes pods must pass synthetic peak load (`1.5x` P99 traffic) with `0` `OOMKill` restarts and `<2%` CPU CFS throttling (`container_cpu_cfs_throttled_periods_total`).
- **Telemetry Coverage Gate**: `>=95%` of monthly `EffectiveCost` carries mandatory allocation tags (`team`, `service`, `env`, `cost_center`) inside FOCUS reports.
- **Real-Time Anomaly Gate**: Budget alerts trigger via Slack/PagerDuty on **hourly burn-rate deviation** (`>2.5x` 7-day rolling same-hour baseline), never solely on end-of-month invoice thresholds.
- **Audit Deliverable**: Produce a concrete `finops_remediation_ledger.md` listing `ResourceId`, `Current Monthly EffectiveCost`, `Projected Monthly EffectiveCost`, `Blast Radius / Rollback Plan`, and `Unit Cost Impact`.

---

## 5. Interactive Workflow Integration

- **`/grill-me` (Pre-Mutation Interrogation)**: Before recommending commitment purchases or instance downsizes, interrogate the user one question at a time with a recommended default: *"What is your maximum acceptable disruption window for Spot/preemptible workloads (default: graceful 120s drain on stateless workers only, keeping stateful DBs on On-Demand/RI)?"*, *"Which business KPI defines your unit cost denominator—cost per active tenant, per 1k API requests, or per resolved agent task?"*, and *"Are multi-year lock-ins acceptable, or must commitments stay within 1-year Compute Savings Plans?"*
- **`/boost` (Deep Optimization Escalation)**: Escalate to `/boost` when untangling multi-cloud cross-region egress topologies, designing mixed-precision GPU cluster bin-packing across MIG slices, or reconciling shared-Kubernetes split-cost formulas across 50+ microservices.
- **`/learn` (Incident-to-Rule Capture)**: After resolving a surprise bill spike (e.g., forgetting a S3 VPC Endpoint or an unbounded NAT Gateway in a staging module), capture the root-cause Terraform/policy invariant via `/learn` as a permanent OPA/Checkov/Infracost rule so the mistake never recurs.
- **`/automatic-choose-skills` (Cross-Domain Handoffs)**: Route Kubernetes PodDisruptionBudgets and burn-rate SLO alerting to `site-reliability-sre`, public CUR/billing-bucket IAM hardening to `cloud-security-hardening`, GPU inference batching and quantization tuning to `ai-inference-infrastructure`, and multi-stage image slimming (cutting ECR pull egress) to `docker-containerization`.
