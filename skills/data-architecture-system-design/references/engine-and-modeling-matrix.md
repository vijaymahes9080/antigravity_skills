# Storage Engine Selection & Schema Modeling Matrix

## 1. Engine Selection by Workload Physics

| Workload Profile | Primary Fit | Why It Wins | When NOT to Use |
|---|---|---|---|
| **Transactional OLTP + Hybrid Search** | PostgreSQL 17/18 (+ `pgvectorscale`) | Full ACID, rich constraints, JSONB, partial/covering indexes, StreamingDiskANN vectors | Extreme multi-region single-table write TPS > 100k/s |
| **Sub-Second High-Concurrency OLAP** | ClickHouse / Apache Pinot | Columnar SIMD vectorization, sparse primary indexes, materialized rollups | Frequent single-row `UPDATE`/`DELETE` mutations |
| **Single-Node / Embedded Analytics** | DuckDB / SQLite | Zero-ops in-process vectorized SQL over Parquet/Iceberg/Arrow | Multi-writer high-concurrency web OLTP |
| **Lakehouse Multi-Engine Analytics** | Apache Iceberg v3 + Parquet | Open format, Puffin deletion vectors, time travel, engine independence | Sub-20 ms point-lookup user-facing APIs |
| **Global Linearizable Geo-Distributed** | CockroachDB / Cloud Spanner | Raft/Paxos consensus, survivable region failure, external consistency | Single-region apps paying unnecessary 50–150 ms cross-AZ Raft tax |
| **Ultra-High-Ingest Key-Value / IoT** | DynamoDB / ScyllaDB | Predictable single-digit ms latency at massive partition count | Ad-hoc multi-attribute joins or complex aggregations |
| **Deep Multi-Hop Traversal (3–6+ hops)** | Neo4j / Amazon Neptune | Index-free adjacency avoids N-way join explosion | Shallow 1–2 hop foreign keys (recursive CTE in Postgres suffices) |

## 2. PACELC & Consistency Trade-Offs

Do not stop at CAP ("partition tolerance"): apply **PACELC** (*if Partitioned, Availability vs Consistency; Else, Latency vs Consistency*):
- **PC/EC** (PostgreSQL sync-standby, Spanner, CockroachDB): Financial ledgers, inventory reservations, auth permissions—never silently drop committed state.
- **PA/EL** (DynamoDB eventual reads, Cassandra `LOCAL_ONE`): Telemetry counters, clickstreams, view counts—prioritize low latency and write availability, reconcile asynchronously.

## 3. Normalization vs. Selective Denormalization

1. **Default to 3NF/BCNF in OLTP**: Eliminates update anomalies and enforces truth via foreign keys and `UNIQUE`/`CHECK` constraints.
2. **Denormalize Only with Measured Evidence**: Materialized views, counter caches, or JSONB snapshot columns (e.g., freezing `billing_address_snapshot` on `invoices`—which is *domain immutability*, not denormalization!).
3. **Hierarchical Data**: Prefer **Closure Tables** or PostgreSQL `ltree` materialized paths over fragile nested sets (`lft`/`rgt`) when subtrees mutate frequently.

## 4. Multi-Tenancy Isolation Tiers

| Model | Isolation & Compliance | Operational Overhead | Best Fit |
|---|---|---|---|
| **Shared Schema + RLS** | Logical (`tenant_id` composite PKs + Row Level Security) | Lowest; single migration & connection pool | B2B SaaS with 1,000+ SMB tenants |
| **Schema-Per-Tenant** | Moderate; easy single-tenant backup/restore | Medium; catalog bloat & migration fan-out past ~500 schemas | Mid-market SaaS (< 300 tenants) |
| **Database / Cluster Silo** | Physical isolation, per-tenant KMS keys, noisy-neighbor immunity | Highest; automated fleet control plane required | Healthcare/fintech enterprise whales |

*Hybrid Rule*: Put 98% of tenants in Shared Schema + RLS and promote whale/regulated tenants into Silo pools behind a tenant-routing lookup layer.
