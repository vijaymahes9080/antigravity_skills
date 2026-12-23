---
name: database-postgresql-performance-optimization
description: Advanced PostgreSQL 16+ engineering, complex schema design, indexing strategies (B-Tree, GIN, BRIN), query optimization with EXPLAIN ANALYZE, and ACID transactional integrity.
---

# Master PostgreSQL Engineering & Performance Optimization

## 1. Intended Role & Domain
- **Primary Domain**: Data Engineering & Database Architecture
- **Target Roles**: Database Architect, DBA, Principal Backend Engineer
- **Architectural Layer**: Layer 2 (Specialized Data & Storage Engineering)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "postgresql", "postgres optimization", "explain analyze", "sql indexing", "gin index", "brin index", "database migration".
- **Contextual Inferences**: Repositories using PostgreSQL, Alembic, Prisma, Drizzle, Flyway, or raw SQL migrations.
- **Explicit Exclusions**:
  - NoSQL-only tasks (MongoDB, Redis key-value cache, DynamoDB).
  - Client-side browser storage (IndexedDB, LocalStorage).

## 3. Real-Time Execution & Research Workflow

### Step 1: Schema, Migration & Live Version Probe
```powershell
Get-ChildItem -Path . -Include "*.sql","*schema.prisma","*alembic*" -Recurse -Depth 3 -ErrorAction SilentlyContinue | Select-Object FullName
psql --version 2>$null
```
Define tables with explicit primary keys (`UUIDv7` or `BIGINT GENERATED ALWAYS AS IDENTITY`), `ON DELETE` foreign key semantics (`CASCADE` or `RESTRICT`), and `CHECK` constraints. Use `search_web` to verify PostgreSQL 16/17+ release-specific syntax (e.g., `MERGE`, `JSON_TABLE`, `uuidv7()`).

### Step 2: Indexing Strategy Selection
- **B-Tree**: Equality and range queries on high-cardinality keys. Put the most selective equality column first in composite indexes, followed by range columns.
- **GIN**: `JSONB` containment (`@>`) and full-text search (`to_tsvector`).
- **BRIN**: Massive append-only time-series tables naturally ordered by timestamp.

### Step 3: Query Analysis & Profiling
Run `EXPLAIN (ANALYZE, BUFFERS, TIMING)` to identify Sequential Scans, high shared buffer hits/reads, and expensive hash joins.
```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT order_id, total_amount
FROM orders
WHERE customer_id = 42 AND status = 'shipped';
```

### Step 4: Zero-Downtime Index & Migration Rollout
```sql
CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_orders_customer_status
ON orders (customer_id, status)
INCLUDE (total_amount)
WHERE status != 'cancelled';
```

## 4. Efficiency, Effectiveness & Creativity
- **Index-Only Scans**: Avoid `SELECT *` in production queries; select explicit columns and use `INCLUDE (...)` covering indexes to satisfy queries directly from the index.
- **Connection Pool Sizing**: Size pools per worker using `pool_size = (core_count * 2) + effective_spindle_count` via PgBouncer.

## 5. Verification Gates & Quality Standards
- [ ] `EXPLAIN (ANALYZE, BUFFERS)` confirms `Index Scan` or `Index Only Scan` instead of `Seq Scan` on large tables.
- [ ] All migrations include reversible `UP` and `DOWN` scripts; zero destructive `DROP COLUMN`/`DROP TABLE` without a phased deprecation period.
- [ ] 100% parameterized queries (`$1`, `%s`, `?`)—zero string concatenation.
- [ ] Row Level Security (RLS) enforced for multi-tenant isolation where applicable.

## 6. Anti-Patterns & Edge Cases
- **Locking Production Tables**: Running `CREATE INDEX` without `CONCURRENTLY` blocks writes on active tables.
- **Deadlocks**: Always acquire table locks or row updates in a consistent, deterministic order across transactions.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Measure Before Indexing**: Trust `EXPLAIN (ANALYZE, BUFFERS)` on realistic data volumes—every extra index speeds one read and taxes every write and vacuum cycle.
- **Concurrency & Lock Hygiene**: Keep transactions tiny, lock rows in deterministic order, watch `pg_stat_activity`/bloat/autovacuum, and pair B-Tree with GIN/BRIN/partial indexes intentionally.
- **Relational Integrity**: Constraints (`UNIQUE`, `FOREIGN KEY`, `CHECK`) enforce invariants at the speed of C—never rely solely on fragile app-layer checks.
