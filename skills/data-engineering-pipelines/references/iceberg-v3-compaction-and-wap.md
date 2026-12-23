# Apache Iceberg v3, Compaction Budgets & Write-Audit-Publish

## 1. Iceberg v3 Breakthroughs Over v2

| Capability | Iceberg v2 Behavior | Iceberg v3 Improvement | Operational Impact |
|---|---|---|---|
| **Deletes & Updates** | Row-level positional/equality Parquet delete files | **Binary Deletion Vectors** stored in Puffin files | Eliminates read-time delete-file join overhead; instant bitmap skip |
| **Semi-Structured Data** | Opaque JSON strings (`STRING`) | Native **`Variant`** type with optional field shredding | Columnar predicate pushdown inside nested payloads without brittle rigid schemas |
| **Incremental CDC** | Manual snapshot diffing | Persistent **Row Lineage IDs** & sequence numbers | Clean incremental consumption of updates/deletes downstream |

Enable v3 on new tables (`'format-version' = '3'`) where your catalog (Apache Polaris / Nessie / Unity / BigLake) and engines (Spark 3.5+/4.0, Trino, DuckDB) support it.

## 2. File-Sizing, Compaction & Snapshot Hygiene

Unchecked streaming commits choke the Iceberg catalog and query planner:
1. **Target Data File Size**: Compact small files into `128 MB–512 MB` Parquet files (`write.target-file-size-bytes = 268435456`), sorting/Z-ordering by high-cardinality join/filter predicates (`customer_id`, `tenant_id`).
2. **Deletion Vector Rewrite Threshold**: Trigger `rewrite_data_files` when deleted-row ratio inside a data file exceeds `10–15%` or Puffin vector count fragments partition scans.
3. **Metadata & Orphan Cleanup Cadence**:
   - Run `expire_snapshots` daily retaining 7–14 days of rollback history (`retain_last >= 5`).
   - Run `remove_orphan_files` only with `older_than >= 72 hours` so active long-running writers never lose uncommitted Parquet parts!

## 3. Write-Audit-Publish (WAP) Pattern

Never publish unverified data directly to production consumers:

```text
1. Branch/Stage: Create Iceberg branch `audit_2026_12_23` (or WAP commit tag).
2. Write:        Execute Spark / Polars / DuckDB / dbt build into the staged branch.
3. Audit:        Run row-count delta checks (+/- 20% vs 7-day rolling median),
                 zero-null PK checks, and financial sum invariants.
4. Publish:      Fast-forward `main` branch atomically -> consumers see 0 partial states.
```

If step 3 fails, alert on-call while `main` remains clean and queryable for dashboards and ML serving.
