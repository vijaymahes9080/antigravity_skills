---
name: database-postgresql-performance-optimization
description: Advanced PostgreSQL 16–18 engineering, MVCC bloat/vacuum tuning, B-Tree/GIN/BRIN/HNSW/pgvectorscale indexing, EXPLAIN (ANALYZE, BUFFERS) diagnostics, partitioning, and lock-safe migrations.
---

# PostgreSQL Performance Optimization & Internals

## Core Mental Model: MVCC Bloat, Buffer Residency & Lock-Queue Physics

PostgreSQL performance lives or dies on three physical mechanics: (1) **MVCC dead-tuple visibility**—updates write new row versions and rely on autovacuum before transaction IDs (`XID`) wrap around or pages bloat; (2) **buffer-pool residency**—diagnosed strictly via `EXPLAIN (ANALYZE, BUFFERS)` comparing `shared hit` vs `shared read` rather than wall-clock guesswork; and (3) **lock-queue convoys**—even a 5 ms `ACCESS EXCLUSIVE` DDL lock queues behind a long `SELECT` and blocks every subsequent query behind it until connection pools collapse. Never add an index without proving the predicate selectivity and measuring its write/vacuum tax.

## Activation & Scope Boundaries

- **Activate for**: PostgreSQL 16–18 query profiling (`EXPLAIN (ANALYZE, BUFFERS)`), B-tree/GIN/GiST/BRIN/HNSW/`pgvectorscale` indexing, autovacuum & XID wraparound triage, lock-contention debugging, declarative partitioning, PgBouncer pooling, and zero-downtime SQL migrations.
- **Route elsewhere**:
  - Greenfield multi-engine selection, cross-service sharding, or NoSQL vs SQL trade-offs -> [`data-architecture-system-design`](../data-architecture-system-design/SKILL.md).
  - Analytical lakehouses, Iceberg v3, DuckDB, and dbt DAGs -> [`data-engineering-pipelines`](../data-engineering-pipelines/SKILL.md).
  - Async SQLAlchemy / FastAPI connection lifecycle & API pagination -> [`fastapi-pro`](../fastapi-pro/SKILL.md).
  - Alerting SLOs, replication-lag runbooks, and incident response -> [`site-reliability-sre`](../site-reliability-sre/SKILL.md).

## 30-Year Veteran War Stories & Non-Obvious Failure Modes

1. **The `idle in transaction` XID Wraparound Cliff**: An analytics Jupyter notebook left a transaction open (`idle in transaction`) for 38 hours, pinning the global `xmin` horizon. Autovacuum ran repeatedly yet could freeze zero dead tuples; `relfrozenxid` marched toward 2 billion until PostgreSQL halted writes in emergency wraparound protection. Enforce `idle_in_transaction_session_timeout = '5min'` and monitor `age(relfrozenxid)` continuously.
2. **GIN `fastupdate` Pending-List Stall**: A high-ingest JSONB audit table used a GIN index with default `fastupdate = on`. Background writes appended into the pending list smoothly until one unlucky user `SELECT @>` hit `gin_pending_list_limit` (`4 MB`) and paid a surprise 14-second synchronous flush pause. On write-heavy JSONB tables with strict read P99s, set `fastupdate = off` or tune `gin_pending_list_limit` + aggressive autovacuum.
3. **The DDL Lock-Queue Convoy**: A benign-looking `ALTER TABLE orders ADD COLUMN note TEXT` waited behind a 4-minute BI `SELECT`, silently holding the `ACCESS EXCLUSIVE` queue so 400 API `SELECT`s piled up behind it and triggered a site-wide 504 outage in 9 seconds. Always wrap DDL in `SET lock_timeout = '2s'` with retry loops, use `CREATE INDEX CONCURRENTLY`, and prefer `NOT VALID` + `VALIDATE CONSTRAINT`.
4. **Unindexed Foreign Key + `ON DELETE CASCADE` Meltdown**: Deleting 50 parent tenant rows triggered 50 full sequential scans across a 180M-row child `events` table because PostgreSQL auto-indexes primary keys—never foreign keys. Always index every FK column referenced by deletes or joins.

## 2026–2040 PostgreSQL 17/18 & Vector Standards

- **PostgreSQL 17 Adaptive Radix Tree (ART) Vacuum**: Replaced legacy flat dead-tuple arrays with ART, slashing vacuum RAM usage by up to 20x and eliminating multi-pass index vacuum stalls on high-churn tables.
- **PostgreSQL 18 Asynchronous I/O & Partition Ergonomics**: Leverages AIO (`io_method`) to accelerate cold-partition sequential/vacuum scans ~2x, natively cascades `VACUUM`/`ANALYZE` down partitioned parents, adds `ANALYZE ONLY` for parent stats, ships native `uuidv7()` for cache-friendly monotonic UUID keys, and expands `EXPLAIN` telemetry with explicit buffer/index-lookup counts.
- **Billion-Scale Vector Search (`pgvector` + `pgvectorscale`)**: Pair `pgvector` (`halfvec` / HNSW) with `pgvectorscale` (**StreamingDiskANN** + **Statistical Binary Quantization**) and partition by `tenant_id` or date so vector indexes stay fast without blowing RAM budgets.

## Execution Workflow & Verification Gates

### Step 1: Probe Version, Migrations & Live Health
```powershell
Get-ChildItem -Path . -Include "*.sql","*schema.prisma","*alembic*" -Recurse -Depth 3 -ErrorAction SilentlyContinue | Select-Object FullName
psql --version 2>$null
```
Use `search_web` when confirming PostgreSQL 17/18 configuration knobs (`io_method`, `autovacuum_vacuum_max_threshold`, `uuidv7()`, `pgvectorscale` DiskANN build flags).

### Step 2: Profile With `EXPLAIN (ANALYZE, BUFFERS)` Before Touching Indexes
```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, total_amount
FROM orders
WHERE customer_id = 42 AND status = 'shipped'
ORDER BY created_at DESC
LIMIT 20;
```
Look at **`Buffers: shared hit=... read=...`**, **`Rows Removed by Filter`** (signals missing predicate or wrong composite column order), and **`Heap Fetches`** on Index Only Scans (signals stale visibility map / lagging autovacuum).

### Step 3: Lock-Safe Covering Index Deployment
```sql
SET lock_timeout = '2s';
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_orders_cust_status_created
ON orders (customer_id, status, created_at DESC)
INCLUDE (total_amount)
WHERE status <> 'cancelled';
```

### Step 4: Quantitative Acceptance Gates
- **Buffer & Plan Gate**: Hot queries execute `Index Scan` or `Index Only Scan` (`Heap Fetches` minimal), `Buffers: shared read` drops to near-zero on warm runs, and `Rows Removed by Filter` is eliminated on indexed predicates.
- **Safety & Integrity Gate**: Zero blocking DDL without `lock_timeout`, 100% parameterized queries (`$1`), indexed foreign keys on `ON DELETE` paths, and reversible migrations verified in staging.

## Deep References

- Read [references/vacuum-xid-and-lock-diagnostics.md](references/vacuum-xid-and-lock-diagnostics.md) for copy-pasteable `pg_stat_activity` lock-tree queries, XID wraparound alarms, GIN pending-list tuning, bloat inspection, and PG17/18 vacuum settings.
- Read [references/indexing-partitioning-and-pgvectorscale.md](references/indexing-partitioning-and-pgvectorscale.md) for B-tree/GIN/BRIN/HNSW/StreamingDiskANN selection rules, declarative partitioning without global indexes, PgBouncer transaction-pooling traps, and safe DDL retry loops.

## Workflow Command Hooks

- **`/grill-me`**: Before altering indexes, partitioning, or Postgres config, lock down one detail at a time: (1) PostgreSQL major version (16 / 17 / 18) and storage class (local NVMe vs cloud EBS/Aurora), (2) read vs write TPS and P99 SLA (default: P99 < 15 ms), (3) table row count and daily churn/update rate, and (4) PgBouncer session vs transaction pooling mode.
- **`/boost`**: Escalate when debugging intermittent P99 latency spikes under autovacuum/checkpoint I/O saturation, complex planner join-order regressions (correlated columns needing `CREATE STATISTICS`), or StreamingDiskANN index recall/memory tuning.
- **`/learn`**: Whenever you catch an unindexed FK, a missing `lock_timeout`, a stale `idle in transaction` session, or a GIN pending-list spike, add it to your migration linter and `pg_stat_*` monitoring dashboard.
- **`/automatic-choose-skills`**: Delegate greenfield multi-engine modeling to `data-architecture-system-design`, analytical Iceberg/DuckDB offload to `data-engineering-pipelines`, SQLAlchemy/PgBouncer async pooling to `fastapi-pro`, and SLO alerting thresholds to `site-reliability-sre`.
