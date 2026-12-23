---
name: site-reliability-sre
description: Site Reliability Engineering (SRE), Service Level Indicators (SLIs), Service Level Objectives (SLOs), error budgets, Prometheus metrics, Grafana alerting rules, and blameless incident postmortems.
---

# Master Site Reliability Engineering (SRE) & Observability

## 1. Intended Role & Domain
- **Primary Domain**: Infrastructure, Production Operations & Reliability
- **Target Roles**: Site Reliability Engineer (SRE), Platform Engineer, DevOps Lead
- **Architectural Layer**: Layer 2 (Specialized Reliability & Observability)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "sre", "sli slo", "error budget", "prometheus alerting", "grafana dashboard", "postmortem", "incident response", "system reliability".
- **Contextual Inferences**: Production outages, high latency alerts, designing reliability targets for microservices.
- **Explicit Exclusions**:
  - Local UI styling fixes without production infrastructure or metrics context.
  - Low-level chip firmware without networked service infrastructure.

## 3. Real-Time Execution & Research Workflow

### Step 1: Discover Existing Telemetry & Alerting
```powershell
Get-ChildItem -Path . -Include "*alert*.yaml","*alert*.yml","*prometheus*" -Recurse -Depth 3 -ErrorAction SilentlyContinue | Select-Object FullName
```
Use `search_web` if verifying current Prometheus/Alertmanager or OpenTelemetry collector schema syntax.

### Step 2: Define Critical User Journeys (CUJs) & SLIs
- **Availability SLI**: `count(successful_requests) / count(total_valid_requests)`
- **Latency SLI**: `count(requests_faster_than_threshold) / count(total_valid_requests)`

### Step 3: Set SLO Targets & Error Budgets
Example: `99.9%` over a rolling 30-day window = `0.1%` error budget = `43.2 minutes` downtime/month. Establish an error budget freeze policy when exhausted.

### Step 4: Multi-Window Multi-Burn-Rate Alerting
Alert on user impact (SLO burn rate), never raw CPU/RAM alone:
```yaml
groups:
  - name: slo_alerts
    rules:
      - alert: HighErrorRateBurnRate
        expr: (
            sum(rate(http_requests_total{status=~"5.."}[1h]))
            / sum(rate(http_requests_total[1h]))
          ) > (1 - 0.999) * 14.4
        for: 2m
        labels:
          severity: page
        annotations:
          summary: "Service error budget burning at 14.4x rate (2% budget consumed in 1h)"
```

### Step 5: Validate Alert Rules
```powershell
promtool check rules alerts.yaml
```

## 4. Efficiency, Effectiveness & Creativity
- **Sparse Traffic Protection**: Use `or vector(0)` in PromQL denominators/numerators where appropriate to prevent alerts from breaking on sparse traffic.
- **Alert Storm Suppression**: Configure `inhibit_rules` in Alertmanager to suppress downstream leaf-service pages when the root gateway is down.

## 5. Verification Gates & Quality Standards
- [ ] `promtool check rules alerts.yaml` passes with zero syntax errors.
- [ ] Metric labels contain ZERO PII, user emails, or unhashed account IDs (prevents cardinality explosion).
- [ ] Blameless postmortem template includes causal timeline, root cause, and action items.

## 6. Anti-Patterns & Edge Cases
- **Pager Fatigue**: Never page on non-actionable warnings, transient spikes, or raw CPU thresholds.
- **High-Cardinality Labels**: Never put `user_id`, `request_id`, or raw URLs with query strings into Prometheus labels.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **SLOs Drive Priorities**: Measure user-facing SLIs (availability, latency, correctness) and spend error budgets intentionally—balance velocity against reliability with math, not emotion.
- **Eliminate Toil Systematically**: If you do the same manual operational fix twice, automate it with guardrails and observability.
- **Blameless Learning**: Postmortems fix *systems and feedback loops*, never individuals—every incident leaves behind a permanent detector or safeguard.
