---
name: data-engineering-pipelines
description: Scalable data pipeline architecture, dbt transformations, Apache Iceberg v3 & Delta Lake lakehouses, Arrow Flight, DuckDB/Polars, Flink/Kafka streaming, and data contracts.
---

# Data Engineering & Lakehouse Pipelines

## Core Mental Model: The Idempotent Partition & Zero-Copy Lakehouse

Every batch or streaming pipeline must satisfy a single mathematical invariant: replaying `run(partition_window, watermark)` ten times after crashes or backfills yields the exact same table state as running it once. Build on open, vendor-neutral lakehouse formats (**Apache Iceberg v3** with Puffin deletion vectors and native `Variant`), move data between compute engines zero-copy via **Apache Arrow / Arrow Flight**, and validate producer data contracts *before* bad records enter Gold analytics or ML feature stores.

## Activation & Scope Boundaries

- **Activate for**: Lakehouse architecture (Medallion Bronze/Silver/Gold), Apache Iceberg v2/v3 or Delta Lake tables, dbt models and slim CI, Kafka/Flink event-time streaming, Spark/DuckDB/Polars ETL, Arrow Flight services, and producer-boundary data contracts.
- **Route elsewhere**:
  - OLTP database schema design, normalization, and multi-tenant isolation -> [`data-architecture-system-design`](../data-architecture-system-design/SKILL.md).
  - Live PostgreSQL query tuning, vacuuming, and index design -> [`database-postgresql-performance-optimization`](../database-postgresql-performance-optimization/SKILL.md).
  - Single-machine statistical modeling, notebook extraction, and CV split hygiene -> [`reproducible-data-science`](../reproducible-data-science/SKILL.md).
  - Cloud compute/storage tiering budgets and FinOps unit-cost optimization -> [`finops-cloud-cost-engineering`](../finops-cloud-cost-engineering/SKILL.md).

## 30-Year Veteran War Stories & Non-Obvious Failure Modes

1. **The Iceberg v2 Small-File & Positional-Delete Storm**: A Kafka-to-Iceberg CDC pipeline committed every 30 seconds, generating 75,000 tiny 180 KB Parquet files and thousands of positional-delete files per day. Within three weeks, Spark/Trino spent 4 minutes parsing Iceberg manifest metadata before reading a single data byte. Upgrade to **Iceberg v3 binary deletion vectors** (Puffin bitmaps), enforce target file sizes (`128–512 MB`), and schedule bounded compaction budgets.
2. **Non-Idempotent `APPEND` Retry Double-Counting**: A preempted Spark executor retried an `APPEND` micro-batch whose partial Parquet commit had already succeeded, silently double-counting `$4.2M` of daily revenue in Gold financial marts. Never use blind `INSERT/APPEND` for replayable stages—use Iceberg `MERGE`, atomic partition overwrites (`replace_partitions`), or **Write-Audit-Publish (WAP)** branch commits.
3. **Ingestion-Time Filtering Dropping Offline Mobile Events**: A daily dbt model filtered `WHERE DATE(_ingested_at) = CURRENT_DATE - 1`, permanently discarding field-device telemetry buffered offline for 48 hours. Always partition by `event_ts` (event time) with explicit late-arrival watermark windows and incremental `MERGE` lookbacks.
4. **Silent Upstream JSON Mutation**: An upstream microservice renamed `total_cents` to `total_amount` without notice; `json_extract_scalar` quietly emitted `NULL`s across 14 downstream dbt models for 9 days until an executive dashboard hit zero. Enforce strict edge contracts + Dead-Letter Queue (DLQ) quarantine.

## 2026–2040 Lakehouse & Streaming Architecture

- **Apache Iceberg v3 Standard**: Leverage v3 **binary deletion vectors** (stored in Puffin files for instant bitmap filtering without positional-delete join overhead), native **`Variant`** semi-structured shredding (fast nested JSON queries with schema safety), and persistent **row lineage IDs** for clean CDC propagation.
- **Single-Node & Hybrid Compute Shift**: Before provisioning a 40-node Spark cluster, check footprint—**DuckDB** and **Polars** paired with `PyIceberg` and an **Apache Polaris** catalog process sub-terabyte to multi-terabyte Iceberg tables on one beefy NVMe node at 1/10th the cost, speaking **Arrow Flight** zero-copy over the wire.
- **Write-Audit-Publish (WAP)**: Stage Silver/Gold transformations onto an isolated Iceberg/Nessie branch, execute dbt/contract assertions (`not_null`, `unique`, volume anomaly gates), and fast-forward `main` only on 100% green checks.

## Execution Workflow & Verification Gates

### Step 1: Probe Lakehouse Tooling & Project Manifests
```bash
find . -maxdepth 3 \( -name "dbt_project.yml" -o -name "*iceberg*" -o -name "dvc.yaml" -o -name "*contract*.yaml" \) 2>/dev/null
dbt --version 2>/dev/null || python -c "import duckdb, polars; print('duckdb:', duckdb.__version__, 'polars:', polars.__version__)"
```
Use `search_web` when verifying adapter-specific SQL/properties (e.g., `dbt-duckdb` Iceberg writes, Iceberg v3 `format-version = 3` table properties, or Flink SQL watermark syntax).

### Step 2: Idempotent Incremental dbt Model (Iceberg + Lookback Window)
```sql
{{ config(
    materialized='incremental',
    table_type='iceberg',
    unique_key='transaction_id',
    incremental_strategy='merge',
    partition_by=['day(event_ts)'],
    cluster_by=['customer_id']
) }}

WITH staged AS (
    SELECT
        transaction_id,
        customer_id,
        CAST(amount_cents AS BIGINT) AS amount_cents,
        event_ts,
        _ingested_at,
        ROW_NUMBER() OVER (PARTITION BY transaction_id ORDER BY _ingested_at DESC) AS rn
    FROM {{ source('bronze', 'raw_transactions') }}
    {% if is_incremental() %}
    -- 3-day event-time lookback handles late-arriving offline batches idempotently.
    WHERE event_ts >= DATEADD(day, -3, (SELECT MAX(event_ts) FROM {{ this }}))
    {% endif %}
)
SELECT transaction_id, customer_id, amount_cents, event_ts, _ingested_at
FROM staged
WHERE rn = 1 AND transaction_id IS NOT NULL AND amount_cents >= 0
```

### Step 3: Quantitative Acceptance Gates
- **Slim CI & Contract Gate**:
  ```bash
  dbt build --select state:modified+ --defer --state ./prod-manifest
  ```
  Verify 100% `not_null`, `unique`, `relationships`, and `dbt_utils.recency` / volume-delta assertions pass on the WAP staging branch before merge.
- **Idempotency Replay Gate**: Execute the incremental/backfill job twice over the same partition range and assert `COUNT(*)`, `SUM(amount_cents)`, and snapshot row checksums are invariant across runs.

## Deep References

- Read [references/iceberg-v3-compaction-and-wap.md](references/iceberg-v3-compaction-and-wap.md) for Iceberg v3 Puffin deletion vectors, `Variant` shredding, compaction file-size targets, snapshot expiration, and Write-Audit-Publish branching.
- Read [references/streaming-watermarks-and-contracts.md](references/streaming-watermarks-and-contracts.md) for Flink/Kafka event-time watermarks, late-arrival side outputs, Open Data Contract Standard (ODCS) + DLQ routing, and Arrow Flight / DuckDB pipelines.

## Workflow Command Hooks

- **`/grill-me`**: Before building a pipeline, confirm one constraint at a time: (1) freshness SLA (batch hourly/daily vs sub-minute streaming — default: 15-min incremental), (2) late-arriving data window (default: 72-hour event-time lookback), (3) compute footprint (DuckDB/Polars single-node `< 2 TB` vs distributed Spark/Flink), and (4) schema-evolution policy on breaking producer changes (DLQ quarantine vs fail-fast).
- **`/boost`**: Escalate when diagnosing Iceberg metadata/compaction lag, out-of-order Flink watermark stalls across skewed Kafka partitions, or zero-copy Arrow Flight memory pressure under concurrent consumers.
- **`/learn`**: Log every upstream contract break, late-data backfill glitch, or small-file compaction incident as an automated `dbt` / ODCS assertion so it cannot recur silently.
- **`/automatic-choose-skills`**: Delegate transactional schema & CDC outbox design to `data-architecture-system-design`, PostgreSQL source tuning to `database-postgresql-performance-optimization`, ML feature-split determinism to `reproducible-data-science`, and compute/storage cost governance to `finops-cloud-cost-engineering`.
