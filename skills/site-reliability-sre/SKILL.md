---
name: site-reliability-sre
description: >-
  Site Reliability Engineering (SRE) with user-journey SLIs/SLOs, error-budget
  governance, multi-window multi-burn-rate alerting, OpenTelemetry/Prometheus
  cardinality hygiene, graceful degradation, chaos game days, and blameless
  incident postmortems.
---

# Site Reliability Engineering (SRE) & Resilience

Pages should wake a human only when **real users are burning through an error budget fast enough to matter**. Thirty years of keeping distributed systems alive teaches a hard truth: 100% reliability is the wrong target, dashboards without SLOs are pretty wall art, and every "one-off human hero fix" that isn't turned into automation or a guardrail guarantees a repeat outage six months later.

## 1. Boundary Scope & Activation
- **Activate For**: SLI/SLO design, error-budget policies, Prometheus/Alertmanager rules, OpenTelemetry collector hygiene, Grafana dashboards, incident response runbooks, chaos testing, and blameless postmortems.
- **Skip / Hand Off**: Hand off pure query/index tuning to `database-postgresql-performance-optimization`, cloud bill optimization to `finops-cloud-cost-engineering`, single-bug RCA code patches to `root-cause-debugging`, and CI workflows to `devops-ci-cd-github`.

## 2. Veteran Mental Model: User-Impact Physics & Control Loops
Treat reliability as **measurable engineering economics**:
- **CUJ-First Telemetry**: Measure what customers feel (checkout success rate, p99 search latency, data freshness), never proxy noise (CPU at 82%).
- **Error-Budget Contract**: Agree *before* incidents what happens when the 30-day budget hits 0% (freeze risky launches, fund reliability debt, tighten rollout canaries).
- **Load Shedding Over Collapse**: Healthy systems gracefully degrade (drop optional recommendations, return stale-while-revalidate cache, shed excess traffic with `429` + `Retry-After`) instead of entering retry-storm death spirals.

## 3. Production War Stories & Failure Modes
1. **The Cardinality Explosion**: Putting `user_id`, `request_id`, or raw unnormalized URL paths inside a Prometheus label silently balloons TSDB memory until the monitoring stack dies *right during the outage*.
2. **Retry Storms & Thundering Herds**: Three layers of services each retrying 3× with zero jitter turns a 1-second blip into a `27×` self-inflicted DDoS that takes hours to drain.
3. **Pager Fatigue Numbness**: Alerting on non-actionable warnings teaches on-call engineers to acknowledge pages in their sleep—so the one real outage gets ignored for 40 minutes.
4. **Silent Alert Failure (Dead-Man's Switch Missing)**: If the alerting pipeline itself breaks during a network partition, nobody knows the entire product is dark. Always pair alerts with an external heartbeat watchdog.

## 4. 2026–2040 SRE Invariants
- **Multi-Window Multi-Burn-Rate Alerting**: Fire fast pages on `14.4×` burn (5m + 1h windows) and tickets on slow `3×` burn (6h + 3d windows); handle sparse traffic safely (`or vector(0)` carefully scoped).
- **OpenTelemetry-Native Signals**: Correlate metrics, traces, and structured logs via `trace_id` + exemplars so clicking a latency spike jumps directly to the slow span.
- **Automated Toil Elimination & Game Days**: Run periodic failure-injection drills (kill a zone, slow a DB replica, expire a cert) so recovery playbooks are exercised calmly during daylight.

```yaml
groups:
  - name: slo_burn_rate
    rules:
      - alert: CheckoutHighBurnRatePage
        expr: |
          (sum(rate(http_requests_total{service="checkout",status=~"5.."}[1h]))
           / clamp_min(sum(rate(http_requests_total{service="checkout"}[1h])), 0.001))
            > (1 - 0.999) * 14.4
          and
          (sum(rate(http_requests_total{service="checkout",status=~"5.."}[5m]))
           / clamp_min(sum(rate(http_requests_total{service="checkout"}[5m])), 0.001))
            > (1 - 0.999) * 14.4
        for: 2m
        labels: { severity: page, service: checkout }
        annotations:
          summary: "Checkout burning 30d error budget at >14.4x"
          runbook_url: "https://runbooks.internal/checkout-burn-rate"
```

## 5. Deep Reference Guides
- Burn-rate table, Alertmanager inhibition patterns, retry/load-shedding math, and blameless postmortem template: [references/slo-alerting-and-postmortems.md](references/slo-alerting-and-postmortems.md)

## 6. Verification Gates & Commands
```bash
promtool check rules alerts.yaml
```
- **Pass Criteria**: Zero `promtool` syntax warnings, zero high-cardinality or PII labels, every `page` alert carries a tested `runbook_url`, and inhibition rules suppress downstream noise when upstream gateways fail.

## 7. Antigravity Workflow Integration
- **Pre-Design `/grill-me`**: Clarify exact Critical User Journeys, realistic SLO target (99.9% vs 99.99% cost curve), and on-call escalation ownership before writing rules.
- **Post-Incident `/learn`**: Convert every postmortem's root-cause lesson into an automated detector, alert invariant, or `learning_proposal.md` entry.
- **Deep `/boost`**: Escalate during cascading multi-service outages, retry-storm modeling, or subtle memory/TSDB cardinality investigations.
- **Cross-Domain `/automatic-choose-skills`**: Chain `root-cause-debugging` for live code triage, `finops-cloud-cost-engineering` for telemetry retention cost, and `platform-engineering` for golden-path telemetry defaults.
