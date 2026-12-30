---
name: architecture-system-design-review
description: Principal-grade software architecture and system design reviewer covering Evolutionary Architecture, CI fitness functions, Domain-Driven Design (DDD), MADR 4.0 ADRs, distributed resilience, and one-way vs two-way door trade-offs. Use PROACTIVELY before splitting services, altering tenancy, introducing event buses, or changing core data ownership.
metadata:
  model: opus
---

# Architecture & System Design Review

A 30-year architectural review discipline evaluates **coupling direction, failure propagation, and decision reversibility** before drawing boxes and arrows. Most multi-million-dollar rewrites fail not because of a missing message broker, but because teams split deployment units faster than they isolate mutable state.

---

## 1. Role, Scope & `/automatic-choose-skills` Handoffs
- **Primary Domain**: Distributed Systems, Modular Monoliths, DDD Bounded Contexts & Evolutionary Governance
- **Use This Skill For**:
  - Reviewing service boundaries, bounded-context extraction, and data-ownership models
  - Evaluating distributed consistency (Transactional Outbox, CDC, Orchestrated Sagas)
  - Drafting **MADR 4.0** Architecture Decision Records and C4 Mermaid topologies
  - Designing CI **architectural fitness functions** (`import-linter`, `dependency-cruiser`, `ArchUnit`)
- **Explicit Exclusions & Routing**:
  - Local PR correctness, N+1 loops, or AI-slop cleanup without boundary shifts -> `software-code-review-quality`
  - Relational schema normalization or index/query tuning -> `data-architecture-system-design` / `database-postgresql-performance-optimization`
  - SLO error budgets, Prometheus alerts, and runbook hardening -> `site-reliability-sre`
  - Turning an approved design into parallel DAG implementation slices -> `task-decomposition`

---

## 2. Pre-Review Interrogation (`/grill-me`)
Before proposing diagrams or service splits, interrogate ambiguous constraints **one question at a time** (proposing a concrete default for each):
1. **One-Way vs. Two-Way Door**: *"Which decision here cannot be reversed cheaply in 6 months (public wire contract, tenant partition key, event schema, or consistency guarantee)?"*
2. **Failure & Partition Posture**: *"When a downstream dependency stalls for 20 minutes or returns 500s, should this path fail closed, queue asynchronously, or serve stale cached state?"*
3. **Team & Deployment Topology**: *"How many autonomous teams own these modules, and can they genuinely ship without lockstep multi-service releases?"*
4. **10× Load & Saturation Envelope**: *"What is the current vs. 10× peak RPS, fan-out multiplier, and payload size—and which shared lock or connection pool saturates first?"*

---

## 3. Diagnostic Workflow & Live Context Probe

### Step 1: Probe Existing Boundaries, Decisions & Drift
```powershell
git log -n 12 --oneline
Get-ChildItem -Recurse -Depth 3 -Include "*adr*","*.proto","openapi*.y*ml","docker-compose*.y*ml" -ErrorAction SilentlyContinue | Select-Object FullName
```
Inspect recent PRs (`gh pr list --limit 10`) to catch silent architectural drift, and query `search_web` when validating unfamiliar cloud quotas, broker throughput limits, or managed-database connection caps.

### Step 2: Trace Write Ownership & Call Depth
Map module imports, database table writers, and synchronous RPC depth:
- Flag **any table written by >1 service** (shared-DB coupling).
- Flag **any synchronous chain deeper than 3 hops** (`A -> B -> C -> D`), where combined tail latency and partial failure compound exponentially.

### Step 3: Classify Doors & Draft MADR 4.0
Record context, decision drivers, at least two rejected alternatives, and explicit **reversibility triggers** in `docs/decisions/NNNN-title.md` using **MADR 4.0** (`adr-template-minimal.md` for tightly scoped decisions; `adr-template.md` full variant with Decision Drivers and Pros/Cons matrices for high-stakes enterprise decisions) and standardized YAML frontmatter (`status`, `reversibility: one-way | two-way`, `decision-makers`).

### Step 4: Wire CI Fitness Functions
Convert every verbal boundary rule into an automated CI check (`lint-imports`, `depcruise`, `ArchUnit`, or `NetArchTest`) so architectural intent survives team turnover.

---

## 4. Architectural Topology Decision Matrix

| Workload Profile | Recommended Topology | Hidden Trap to Avoid | Mandatory Guardrail |
| :--- | :--- | :--- | :--- |
| **1–4 Teams, <5k RPS, Unified Domain** | **Modular Monolith** (enforced package boundaries) | Premature microservices trading function calls for network partitions | CI import-boundary fitness tests + schema prefix isolation |
| **Independent Scaling / Isolation Needs** | **Bounded Services + Async Events** | Distributed Monolith sharing tables or lockstep DTO libraries | Database-per-service + Transactional Outbox + contract CI |
| **Read-Heavy Analytics vs. OLTP Writes** | **CQRS Read Projections** (selective) | Applying full Event Sourcing to simple CRUD workflows | Idempotent projection rebuilds + replica read-your-writes pinning |
| **Multi-Step Cross-Domain Mutations** | **Orchestrated Saga** | Choreographed event ping-pong with unlogged compensation failures | Persistent Saga state machine + idempotent compensations |

---

## 5. Veteran Failure Modes & 2026–2040 Invariants
- **Retry Amplification ($R^d$)**: If 4 synchronous hops each retry 3 times on timeout, a brief leaf brownout multiplies traffic by $3^4 = 81\times$, turning a minor glitch into a self-inflicted outage. Retry **only at the outermost edge** with full jitter and a `<=10%` token-bucket retry budget, propagating remaining request deadlines downstream.
- **Dual-Write Split Brain**: Mutating PostgreSQL and emitting to Kafka inside the same handler without a **Transactional Outbox** (or WAL CDC) guarantees lost or phantom events whenever a worker crashes mid-request.
- **Connection Pool Collapse**: Scaling stateless pods from 10 to 100 without bounding per-pod DB pools exhausts `max_connections` and thrashes PostgreSQL context switching—insert PgBouncer (transaction mode) and size bulkheads per workload criticality.
- **2026+ Agentic & Contract Invariants**: Pair every cross-context interface with versioned OpenAPI 3.1/3.2, AsyncAPI, or Protobuf schemas, and run automated fitness functions plus MADR 4.0 rubric checks in CI so AI-assisted feature PRs cannot silently punch holes through domain layers.

---

## 6. Escalation & Institutional Memory (`/boost`, `/learn`)
- **Escalate via `/boost`**: Invoke `/boost` when untangling cyclic bounded-context dependencies, multi-region active-active split-brain trade-offs, or high-fan-out Saga compensation deadlocks.
- **Capture via `/learn`**: Whenever an incident or painful refactor exposes a hidden structural coupling (e.g., *"sync billing webhook cannot share the checkout worker pool"*), promote that invariant into a permanent CI fitness rule and log it in `learning_proposal.md`.

---

## 7. Reference Library & Verification Gate
- [fitness-functions-and-madr4.md](./references/fitness-functions-and-madr4.md) — CI boundary linters (`import-linter`, `dependency-cruiser`, `ArchUnit`), distributed-monolith scorecard, and MADR 4.0 template.
- [resilience-and-failure-calculus.md](./references/resilience-and-failure-calculus.md) — Cascading timeout law, Outbox vs. WAL CDC vs. Saga trade-offs, bulkhead sizing, and read-your-writes pinning.

**Verification Gate**:
- Every `High`-impact recommendation names exact module/service boundaries, documents rejected alternatives in MADR 4.0, defines a rollback/degradation strategy, and pairs with an executable CI fitness check or load/chaos test.
- Zero circular module dependencies and zero shared mutable tables across independent bounded contexts.
