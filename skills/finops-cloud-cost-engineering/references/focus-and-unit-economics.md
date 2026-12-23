# FOCUS 1.1/1.2+ Normalization & AI Unit Economics

## 1. FOCUS Core Schema Alignment (Multi-Cloud & AI)

The **FinOps Open Cost and Usage Specification (FOCUS)** eliminates vendor-specific billing jargon (AWS CUR vs. GCP BigQuery Export vs. Azure Cost Management) by enforcing unified columns:

| FOCUS Column | Purpose | FinOps Rule |
| :--- | :--- | :--- |
| `BilledCost` | Cash amount invoiced in the period | Never use alone for daily engineering showback (distorted by upfront RI purchases). |
| `EffectiveCost` | Amortized cost including commitment discounts & amortized upfront fees | **Primary metric** for unit economics, anomaly detection, and team showback. |
| `ListCost` | Public on-demand price before any discounts | Measures total commercial + commitment discount leverage (`1 - EffectiveCost / ListCost`). |
| `ConsumedQuantity` / `ConsumedUnit` | Normalized usage volume (`Hours`, `GB`, `Tokens`, `GPU-Hours`) | Required to compute unit rates and decouple volume growth from price drift. |
| `ChargeCategory` | `Usage`, `Purchase`, `Tax`, `Credit`, `Adjustment` | Filter `ChargeCategory = 'Usage'` when evaluating runtime efficiency. |
| `ServiceCategory` | Canonical bucket (`Compute`, `Storage`, `Networking`, `AI and Machine Learning`) | Enables cross-cloud spend parity dashboards. |

## 2. DuckDB Local Analysis Queries on Exported FOCUS Parquet/CSV

Run fast zero-warehouse audits locally with DuckDB (`duckdb -c "..."`):

```sql
-- 1. Effective Spend & Discount Leverage by ServiceCategory
SELECT
  ServiceCategory,
  ProviderName,
  ROUND(SUM(EffectiveCost), 2) AS effective_usd,
  ROUND(SUM(ListCost), 2) AS list_usd,
  ROUND(100.0 * (1.0 - SUM(EffectiveCost) / NULLIF(SUM(ListCost), 0)), 1) AS discount_pct
FROM read_parquet('focus_billing/*.parquet')
WHERE ChargeCategory = 'Usage'
GROUP BY 1, 2
ORDER BY effective_usd DESC;

-- 2. AI/LLM & GPU Unit Cost Tracking (Tokens vs GPU-Hours)
SELECT
  COALESCE(Tags['team'], 'untagged') AS team,
  ServiceName,
  ConsumedUnit,
  SUM(ConsumedQuantity) AS total_units,
  ROUND(SUM(EffectiveCost), 2) AS effective_usd,
  ROUND(SUM(EffectiveCost) / NULLIF(SUM(ConsumedQuantity), 0), 6) AS usd_per_unit
FROM read_parquet('focus_billing/*.parquet')
WHERE ServiceCategory = 'AI and Machine Learning'
GROUP BY 1, 2, 3
ORDER BY effective_usd DESC;
```

## 3. Split-Cost Allocation for Shared GPU & Kubernetes Clusters

When 8 microservices or tenant inference jobs share one multi-GPU node (`p5.48xlarge` or `a3-highgpu-8g`):
1. **Never split evenly by pod count**—one heavy LLM worker consuming 75% VRAM would be subsidized by lightweight health-check pods.
2. **Weighted Resource Allocation (OpenCost / Kubecost model)**: Compute each pod's share using the **dominant bottleneck dimension** (`max(cpu_share, memory_share, gpu_vram_share)`), then allocate **cluster idle slack** back proportionally to requesting teams so 100% of the node's `EffectiveCost` reconciles to zero unallocated remainder.
3. **AI Token Guardrail KPIs**:
   - Track `Prompt Cache Hit Ratio` (`cached_input_tokens / total_input_tokens`); target `>=70%` on repetitive system prompts and RAG prefixes.
   - Track `Cost per Successful Task` alongside `Cost per 1M Tokens`—a cheaper model that fails and retries 4x costs more per resolved task than a frontier model succeeding in 1 turn.
