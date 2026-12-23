# Vacuum, XID Wraparound & Lock-Tree Diagnostics

## 1. Live Blocking Lock Tree Query

Never kill random PIDs blindly—inspect who is blocking whom right now:

```sql
SELECT
    blocked.pid AS blocked_pid,
    blocked.wait_event_type || ':' || blocked.wait_event AS wait_info,
    now() - blocked.query_start AS blocked_duration,
    left(blocked.query, 90) AS blocked_query,
    blocker.pid AS blocker_pid,
    blocker.state AS blocker_state,
    now() - blocker.xact_start AS blocker_xact_age,
    left(blocker.query, 90) AS blocker_query
FROM pg_stat_activity blocked
JOIN LATERAL unnest(pg_blocking_pids(blocked.pid)) AS bp(pid) ON TRUE
JOIN pg_stat_activity blocker ON blocker.pid = bp.pid
ORDER BY blocked_duration DESC;
```

**Mandatory Timeout Guardrails** (set in `postgresql.conf` or role defaults for OLTP roles):
- `idle_in_transaction_session_timeout = '5min'` (prevents stale BI/notebook sessions from pinning `xmin`).
- `statement_timeout = '30s'` (for interactive web roles; override explicitly in batch/migration roles).
- `lock_timeout = '2s'` (mandatory before every `ALTER TABLE` / DDL statement).

## 2. XID Wraparound & Autovacuum Starvation Audit

```sql
SELECT
    c.oid::regclass AS table_name,
    age(c.relfrozenxid) AS xid_age,
    round(100.0 * age(c.relfrozenxid) / 2147483647, 2) AS pct_to_wraparound,
    s.n_dead_tup,
    s.n_live_tup,
    s.last_autovacuum,
    s.last_autoanalyze
FROM pg_class c
JOIN pg_stat_user_tables s ON s.relid = c.oid
WHERE c.relkind IN ('r', 'm')
ORDER BY age(c.relfrozenxid) DESC
LIMIT 20;
```

- **Alert Thresholds**: Investigate at `pct_to_wraparound > 25%` (`> 500M` XIDs); page on-call at `> 50%`.
- **High-Churn Autovacuum Overrides** (default 20% scale factor starves 100M-row tables because 20M rows must die before vacuum runs!):
  ```sql
  ALTER TABLE hot_orders SET (
      autovacuum_vacuum_scale_factor = 0.01,
      autovacuum_vacuum_threshold = 5000,
      autovacuum_analyze_scale_factor = 0.005,
      autovacuum_vacuum_cost_limit = 2000
  );
  ```

## 3. PostgreSQL 17/18 Vacuum & GIN Pending-List Hygiene

- **PostgreSQL 17+**: Dead-tuple tracking uses Adaptive Radix Trees (`maintenance_work_mem` up to 1 GB+ actually scales cleanly without 64-bit array limits or multi-pass index scans).
- **PostgreSQL 18+**: Configure `io_method = 'worker'` (or `'io_uring'` on supported Linux kernels) so sequential scans and vacuum read-ahead run asynchronously; note that `VACUUM` / `ANALYZE` on partitioned parents now cascades automatically, and `ANALYZE ONLY parent_tbl` refreshes parent histograms without re-scanning child partitions.
- **GIN `fastupdate` Stall Fix**: If `pg_stat_statements` shows sudden multi-second P99 spikes on JSONB/full-text `SELECT @>` queries, inspect `gin_pending_list_limit` and disable deferred pending lists on latency-sensitive indexes:
  ```sql
  ALTER INDEX idx_events_payload_gin SET (fastupdate = off);
  ```
