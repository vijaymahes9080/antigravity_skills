# Distributed Resilience & Failure-Mode Calculus

## 1. Retry Amplification & Timeout Budgets
Every synchronous hop amplifies tail latency and failure load.

### The Cascading Timeout Law
If Service `A` has an HTTP timeout of `2000ms` and calls Service `B`, `B` cannot have a `5000ms` DB timeout—`A` will sever the connection while `B` continues burning CPU and DB locks on an orphaned request.
- **Invariant**: Propagate remaining **deadline** (`grpc-timeout` or `X-Request-Deadline`) across hops; each downstream call receives `min(local_cap, remaining_deadline - safety_margin)`.
- **Retry Placement**: Retry *only* at the outermost caller (or client SDK) with **full jitter** (`sleep = random(0, min(cap, base * 2^attempt))`), and enforce a **token-bucket retry budget** (cap retries at <=10% of active request volume) so brownouts do not trigger $R^d$ retry storms.

---

## 2. Transactional Outbox vs. Log-Based CDC vs. Saga

| Pattern | When to Choose | Hidden Failure Mode | Required Guardrail |
| :--- | :--- | :--- | :--- |
| **Outbox + Polling Relay** | Moderate event rate (<5k/s), simple ops | Row-lock contention & table bloat on high churn | Partition/prune published rows; use `SKIP LOCKED` |
| **Outbox + WAL CDC (Debezium)** | High throughput, strict ordering | Schema migration / WAL slot retention disk-full outage | Monitor replication slot lag; pin Avro/Protobuf compatibility |
| **Orchestrated Saga** | Multi-step workflows with business compensations | Non-idempotent compensation leaving half-refunded state | Persist Saga state machine; make every step + compensation idempotent |
| **Choreographed Events** | Loose notifications across independent domains | Distributed ping-pong loops & invisible failure states | Correlation IDs + OpenTelemetry distributed traces + dead-letter alerts |

---

## 3. Bulkheads & Pool Sizing Calculus
Never let one slow tenant or degraded third-party webhook exhaust the global thread/connection pool:
- **PostgreSQL Pool Sizing**: Total active connections across all pods must stay below DB `max_connections` (or route through PgBouncer in transaction mode). Oversized app pools cause context-switching collapse under lock contention.
- **Separate I/O Pools**: Isolate critical user-facing reads from slow background/webhook workers using distinct HTTP client pools and worker queues.
- **Read-Your-Writes Trap**: When routing reads to async replicas, immediately pin a user's own session to the primary (via LSN/GTID token or short TTL cookie) right after mutations so UI reloads never appear to "lose" saved data.
