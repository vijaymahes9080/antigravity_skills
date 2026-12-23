---
name: data-engineering-pipelines
description: Scalable data pipeline architecture, dbt transformations, Apache Iceberg & Delta Lake open table formats, Spark, Flink streaming, Kafka event buses, data contracts, and data mesh governance.
---

# Master Data Engineering & Lakehouse Pipelines

## 1. Intended Role & Domain
- **Primary Domain**: Backend, APIs & Data Platforms
- **Target Roles**: Senior Data Engineer, Analytics Engineer, Data Platform Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"data pipeline"`, `"dbt transformation"`, `"apache iceberg"`, `"delta lake"`, `"spark streaming"`, `"flink pipeline"`, `"kafka event stream"`, `"data contract"`, `"data mesh"`, `"lakehouse architecture"`.
- **Contextual Inferences**: Batch/streaming ETL/ELT, Medallion lakehouses (Bronze/Silver/Gold), schema governance.
- **Chained Predecessors**: `data-architecture-system-design`, `reproducible-data-science`, `database-postgresql-performance-optimization`.
- **Explicit Exclusions**:
  - Single-DB OLTP CRUD operations → use `fastapi-pro` or `database-postgresql-performance-optimization`.
  - Ad-hoc exploratory notebooks → use `reproducible-data-science`.

## 3. Real-Time Execution & Research Workflow
1. **Live Docs & Pipeline/Model Inspection**:
   - Use `search_web` to verify latest dbt-core/dbt-adapters syntax, Apache Iceberg table properties, or Spark/Flink connector compatibility.
   ```bash
   find . -name "dbt_project.yml" -o -name "*iceberg*" -o -name "*pipeline*.py" 2>/dev/null
   dbt --version 2>/dev/null || echo "dbt not installed"
   ```
2. **Medallion Lakehouse Design**:
   - **Bronze**: Immutable raw ingestion with `_ingested_at`, `_source_file` (never delete raw Bronze partitions).
   - **Silver**: Deduplicated, schema-validated, normalized tables (Iceberg/Delta Lake with compaction & Z-Order clustering).
   - **Gold**: Business aggregates, metrics marts, and feature stores.
3. **Data Contracts & Schema Governance**:
   - Enforce producer-boundary contracts (JSON Schema / Protobuf / Avro / Pydantic) and route malformed events to a Dead-Letter Queue (DLQ).
4. **Incremental dbt Transformations**:
   - Use `ref()`/`source()`, `incremental_strategy='merge'`, and `not_null`, `unique`, `relationships`, and freshness tests.

```sql
{{ config(
    materialized='incremental',
    table_type='iceberg',
    unique_key='transaction_id',
    incremental_strategy='merge',
    cluster_by=['customer_id', 'transaction_date']
) }}

WITH raw_source AS (
    SELECT
        CAST(json_extract_scalar(raw_payload, '$.id') AS VARCHAR) AS transaction_id,
        CAST(json_extract_scalar(raw_payload, '$.customer_id') AS VARCHAR) AS customer_id,
        CAST(json_extract_scalar(raw_payload, '$.amount') AS DECIMAL(12, 2)) AS amount,
        FROM_ISO8601_TIMESTAMP(json_extract_scalar(raw_payload, '$.timestamp')) AS transaction_timestamp,
        _ingested_at
    FROM {{ source('bronze', 'raw_transactions') }}
    {% if is_incremental() %}
    WHERE _ingested_at > (SELECT MAX(_ingested_at) FROM {{ this }})
    {% endif %}
)
SELECT transaction_id, customer_id, amount, DATE(transaction_timestamp) AS transaction_date, _ingested_at
FROM raw_source
WHERE transaction_id IS NOT NULL AND amount > 0
```

## 4. Efficiency, Effectiveness & Creativity
- **Partition Pruning & Clustering**: Partition by event date and cluster by high-cardinality join keys (`customer_id`) to cut Iceberg/Delta scan costs by 80%+.
- **Slim CI / State-Based Builds**: Run `dbt build --select state:modified+ --defer --state ./prod-manifest` in PRs to test only modified models and their downstream dependents against production state.

## 5. Verification Gates & Quality Standards
- **dbt & Contract Gate**:
  ```bash
  dbt compile && dbt test --select state:modified+
  ```
  Verify zero schema-contract breaks and 100% passing `not_null`/`unique` tests.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Mutating or deleting raw Bronze data (destroys replayability and auditability).
- **Edge Case**: Late-arriving streaming events—use watermarked event-time windows and idempotent `MERGE` upserts.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Idempotency & Backfillability**: Every pipeline run over a time partition must produce the exact same output whether run once or ten times—makes incident recovery effortless.
- **Data Contracts at the Edge**: Enforce schema, nullability, freshness, and volume contracts at ingestion so garbage never poisons downstream analytics or ML training sets.
- **Observability Over Hope**: Instrument row-count deltas, lag SLAs, and lineage automatically; alert on silent anomalies before executives spot broken dashboards.
