# Indexing, Partitioning & `pgvectorscale` Tuning

## 1. Index Selection Matrix

| Index Type | Best Predicate & Workload | Veteran Rules & Traps |
|---|---|---|
| **B-Tree** | `=`, `<`, `>`, `BETWEEN`, `ORDER BY`, `IS NULL` | Put equality columns first, range/sort columns last (`(tenant_id, status, created_at DESC)`). Add `INCLUDE (...)` for Index-Only Scans. |
| **Partial B-Tree** | Skewed hot subset (`WHERE status = 'pending'`) | Shrinks index 10–50x so the active working set fits inside `shared_buffers`. |
| **GIN** | `JSONB` `@>`, arrays `&&`/`@>`, `tsvector` | Use `jsonb_path_ops` for `@>`-only lookups (smaller, faster). Watch `fastupdate` stalls on heavy writes. |
| **BRIN** | Append-only multi-TB tables physically correlated with `created_at` | Tiny (`1000x` smaller than B-Tree). Breaks completely if `UPDATE`/`VACUUM` scatters timestamps—set `pages_per_range = 32..64`. |
| **HNSW (`pgvector`)** | High-recall ANN `<=>` / `<->` fitting in RAM | Use `halfvec` (FP16) to cut RAM 50% with near-zero recall loss. Set `hnsw.ef_search` per session for recall/latency balance. |
| **StreamingDiskANN (`pgvectorscale`)** | Tens/hundreds of millions of vectors exceeding RAM | Combines DiskANN graph + Statistical Binary Quantization (SBQ) for disk-resident speed and minimal memory footprint. |

## 2. Declarative Partitioning Without Global Indexes

PostgreSQL enforces uniqueness/PKs only when the **partition key is included in the constraint** (no global cross-partition indexes):
- **Rule 1**: Pick a partition key (`created_at` monthly/weekly for time-series; `tenant_id` hash/list for multi-tenant isolation) that appears in 95%+ of hot `WHERE` clauses so **partition pruning** eliminates 99% of child tables at plan time.
- **Rule 2**: Instant Retention Drops—`DROP TABLE events_2025_01` (or `DETACH PARTITION CONCURRENTLY`) reclaims terabytes in milliseconds with zero vacuum bloat, unlike `DELETE FROM events WHERE created_at < ...`.
- **Rule 3**: Never create 10,000 tiny child partitions in one table—planner lock acquisition (`AccessShareLock` on all partitions before pruning) degrades past ~500–1,000 active partitions per query.

## 3. Lock-Safe DDL Retry Loop & PgBouncer Hygiene

- **PgBouncer Transaction Pooling**: Never use session-level `SET LOCAL` outside explicit `BEGIN...COMMIT`, `PREPARE` statements without protocol-level support, or advisory session locks (`pg_advisory_lock`) when running `pool_mode = transaction`—use `pg_advisory_xact_lock` instead.
- **Invalid Concurrent Index Recovery**: If `CREATE INDEX CONCURRENTLY` fails mid-build (e.g., duplicate key violation on `UNIQUE`), it leaves behind an `INVALID` index that taxes writes without serving reads. Check `pg_index WHERE NOT indisvalid`, `DROP INDEX CONCURRENTLY`, fix data, and rebuild.
- **Safe Migration Wrapper**:
  ```sql
  SET lock_timeout = '2s';
  -- Wrap in a 3-attempt backoff retry in your migrator so transient lock waits never break deploys.
  ALTER TABLE orders ADD CONSTRAINT fk_orders_customer
      FOREIGN KEY (customer_id) REFERENCES customers(id) NOT VALID;
  ALTER TABLE orders VALIDATE CONSTRAINT fk_orders_customer; -- Only takes ShareUpdateExclusiveLock!
  ```
