# Zero-Downtime Migrations, Scaling & Resilience

## 1. Expand-and-Contract Migration Runbook

Never deploy a breaking `ALTER TABLE` and application code change in the same release:

1. **Phase 1 — Expand (Backward-Compatible)**:
   - Add new nullable column or shadow table; deploy dual-write trigger or application dual-write (or `GENERATED ALWAYS` / view compatibility).
   - App version `N` still reads old column; `N+1` writes both.
2. **Phase 2 — Batched Backfill**:
   - Backfill historical rows in bounded key-range chunks (`1,000–10,000` rows/tx, `50 ms` sleep between batches) so replication lag and autovacuum stay flat.
   - Verify row parity (`COUNT`, checksums) between old and new representations.
3. **Phase 3 — Switch Reads & Enforce Constraints**:
   - Validate `NOT NULL` / `FOREIGN KEY` safely in Postgres via `ADD CONSTRAINT ... CHECK (col IS NOT NULL) NOT VALID` followed by `VALIDATE CONSTRAINT` (avoids `ACCESS EXCLUSIVE` lock during scan).
   - Switch reads to the new column/table behind a feature flag.
4. **Phase 4 — Contract (Delayed Cleanup)**:
   - Keep old writes alive for one rollback window (24–72h), then stop writing old column and drop it only after zero active readers remain.

## 2. Transactional Outbox + CDC (No Brittle Dual-Writes)

Writing to PostgreSQL and publishing to Kafka/Redis in the same request handler causes silent split-brain if the process crashes between commits:
- Write domain state **and** an `outbox_events` row inside the **same local ACID transaction**.
- Tail `outbox_events` via **Debezium CDC** (WAL logical decoding) or a `FOR UPDATE SKIP LOCKED` relay worker with idempotent consumer keys (`event_id`).

## 3. Shard-Key Skew, Caching & Stampede Defense

- **Shard-Key Salting**: If a partition key has extreme Zipfian skew, append a bounded hash suffix (`tenant_id + "_" + (hash(item_id) % 16)`) for writes and scatter-gather 16 parallel reads only for hot tenants.
- **Cache-Aside Stampede Prevention**: Combine Redis **singleflight / mutex coalescing** with **probabilistic early expiration (XFetch)** so a single expired hot key never triggers 5,000 simultaneous DB queries.
- **Consistent Read/Write Splitting**: Route read-your-own-writes requests to primary (or track WAL LSN cursor) for 2–5 seconds after user mutation to prevent stale replica UI glitches.

## 4. Backup, RPO/RTO & Chaos Verification

- **RPO / RTO Alignment**: Continuous WAL archiving (PITR) for `RPO < 60s`; warm cross-AZ synchronous standby for `RTO < 2 min`; asynchronous cross-region DR replica for regional outages.
- **The Unverified Backup Rule**: An untested backup does not exist. Automate monthly automated restore drills into an ephemeral sandbox and assert row counts, foreign-key integrity, and PITR timestamp accuracy.
