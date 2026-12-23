# Streaming Watermarks, Data Contracts & Arrow Flight

## 1. Event-Time Watermarks & Skewed Partitions

Processing time (`ingestion_ts`) breaks replayability; always aggregate by **event time**:
- **Bounded Out-of-Orderness**: Configure watermarks (`WATERMARK FOR event_ts AS event_ts - INTERVAL '5' MINUTES`) based on measured P99 network delay, not guesswork.
- **Idle-Partition Trap**: If one Kafka partition receives zero events at 3 AM while 15 others advance, Flink's global watermark freezes at the idle partition's last timestamp and stalls every downstream window! Always enable `table.exec.source.idle-timeout = '60s'` (or `WatermarkStrategy.withIdleness(...)`).
- **Late Data Side Outputs**: Route events arriving *after* window watermark closure to an explicit late-events Iceberg partition or re-aggregation topic rather than dropping them silently.

## 2. Producer-Boundary Data Contracts (ODCS) & DLQ

Catch breaking schema shifts at the Kafka/API edge before they poison Bronze->Silver->Gold:
1. Define machine-readable contracts (Open Data Contract Standard YAML, Protobuf, or Avro Schema Registry with `BACKWARD` compatibility).
2. Validate incoming payloads at stream ingestion: valid records land in `bronze.valid_*`; malformed or contract-violating payloads route to `bronze.dlq_*` tagged with `error_code`, `schema_version`, and raw payload bytes.
3. Alert when `dlq_rate > 0.5%` over a 5-minute window so producers fix regressions before downstream marts degrade.

## 3. DuckDB, Polars & Arrow Flight One-Server Acceleration

For datasets up to multi-terabyte scale:
- **Zero-Copy Arrow Flight**: Serve curated Gold/Silver tables or DuckDB query results over gRPC **Arrow Flight** streams directly into Polars/PyTorch/BI clients—avoiding JSON/CSV serialization and ODBC row-by-row bottlenecks.
- **Polars Streaming Engine**: Use `pl.scan_parquet(...)` / `pl.scan_iceberg(...)` with `.collect(engine="streaming")` to process files larger than local RAM via out-of-core execution without spinning up JVM clusters.
- **dbt Slim CI**: Persist `manifest.json` from main deployments and run `dbt build --select state:modified+ --defer --state ./prod-manifest` in every PR so downstream breakage is caught pre-merge in seconds.
