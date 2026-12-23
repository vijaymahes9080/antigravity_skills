# Evolutionary Fitness Functions & MADR 4.0 Playbook

## 1. Distributed Monolith Scorecard
Before approving a microservice split or reviewing an existing multi-service topology, score these five structural signals:

| Signal | Healthy Boundary | Distributed Monolith Symptom | Mandatory Remediation |
| :--- | :--- | :--- | :--- |
| **Data Ownership** | 1 service owns schema writes; others read via API/events | Multiple services `INSERT`/`UPDATE` shared tables | Introduce API/outbox owner; ban cross-schema foreign keys |
| **Release Coupling** | Services deploy independently on any commit | Teams coordinate lockstep multi-service releases | Version contracts (expand-and-contract); decouple shared DTO packages |
| **Call Depth** | Sync depth <= 2; async events for cross-domain work | Chain `A -> B -> C -> D` per user request | Collapse chatty sync hops; materialize read projections |
| **Failure Blast Radius** | Leaf outage degrades non-critical UI gracefully | Leaf 500 cascades into global outage | Bulkheads, edge-only retries, circuit breakers, stale-while-error |
| **Shared Libraries** | Thin cross-cutting SDKs (logging, auth parsing) | Shared domain logic library forcing simultaneous bumps | Duplicate stable value objects per bounded context |

---

## 2. Triggered CI Fitness Functions (Code-Enforced Boundaries)
Paper architecture diagrams decay within weeks. Encode boundary rules in CI so violations fail the build:

### Python (`import-linter`)
```ini
# .importlinter
[importlinter]
root_package = app

[importlinter:contract:modular_monolith_layers]
name = Enforce Hexagonal Domain Purity
type = forbidden
source_modules =
    app.domain
forbidden_modules =
    app.adapters
    app.infrastructure
    sqlalchemy

[importlinter:contract:context_isolation]
name = Prevent Cross-Context Internal Imports
type = independence
modules =
    app.billing
    app.inventory
    app.identity
```
Run in CI: `lint-imports` (exits non-zero on any illicit cross-context or domain-to-DB import).

### TypeScript / Node (`dependency-cruiser`)
```javascript
// .dependency-cruiser.cjs
module.exports = {
  forbidden: [
    {
      name: 'no-circular-contexts',
      severity: 'error',
      from: {},
      to: { circular: true }
    },
    {
      name: 'domain-must-not-import-infra',
      severity: 'error',
      from: { path: '^src/[^/]+/domain' },
      to: { path: '^src/[^/]+/(infra|http|db)' }
    }
  ]
};
```
Run in CI: `npx depcruise src --config .dependency-cruiser.cjs`.

### Java (`ArchUnit`) / .NET (`NetArchTest`)
Assert `noClasses().that().resideInAPackage("..domain..").should().dependOnClassesThat().resideInAPackage("..infrastructure..")` inside the standard test suite so IDE runs catch coupling before commit.

---

## 3. MADR 4.0 Architecture Decision Record Template
Store under `docs/decisions/NNNN-short-title.md`. Keep decisions concise and append-only (never rewrite history—supersede old ADRs):

```markdown
---
status: accepted # proposed | accepted | deprecated | superseded by ADR-XXXX
date: 2026-12-23
decision-makers: [Principal Architect, Domain Lead]
reversibility: one-way # one-way | two-way
---

# ADR-0014: Adopt Transactional Outbox for Billing Events

## Context and Problem Statement
Order state updates in PostgreSQL and Kafka event emissions currently run as uncoordinated dual writes, dropping ~0.2% of invoices during pod evictions.

## Decision Drivers
* Zero lost billing events under pod termination or broker restarts.
* Sub-500ms p99 event propagation lag.
* Avoid XA/2PC distributed locks across PostgreSQL and Kafka.

## Considered Options
1. **Transactional Outbox + Debezium/Polling Relay** (Chosen)
2. Dual-write with best-effort retry queue in app memory
3. Full Event Sourcing with EventStoreDB

## Decision Outcome
Chosen option: **Transactional Outbox** inside the `billing` schema. Order mutations and `outbox_events` inserts share one local ACID transaction; a polling/CDC relay publishes idempotent events with `event_id` deduplication on consumers.

### Confirmation & Fitness Gate
* CI fitness check: forbid direct Kafka producer imports inside `billing/domain/*`.
* Runtime invariant: alert if `MAX(now() - created_at)` on unpublished `outbox_events` exceeds 5 seconds.
```
