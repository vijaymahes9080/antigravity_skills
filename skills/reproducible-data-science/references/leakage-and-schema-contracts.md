# Data Leakage Taxonomy, Schema Contracts & Lineage

## 1. The Five Silent Data Leakage Traps

| Leakage Class | Root Cause | Fix & Automated Guard |
|---|---|---|
| **Pre-Split Preprocessing** | Fitting `StandardScaler`, PCA, TF-IDF, or `KNNImputer` before `train_test_split` | Wrap inside `sklearn.pipeline.Pipeline` or `ColumnTransformer`; fit strictly inside CV folds |
| **Temporal / Look-Ahead** | Random K-fold on time-indexed events or joining post-event `updated_at` feature tables | Use `TimeSeriesSplit` / out-of-time holdouts and DuckDB `ASOF JOIN` (`feature_ts <= label_ts`) |
| **Group / Entity Overlap** | Same `patient_id`, `user_id`, or `device_id` appearing in both train and validation | Use `StratifiedGroupKFold(groups=entity_id)` and assert `set(train_ids).isdisjoint(test_ids)` |
| **Target Proxy Column** | Columns populated *after* outcome (`cancellation_reason`, `refund_amount`, `discharge_code`) | Maintain an explicit allowlist of point-in-time `t0` features; fail CI on unlisted columns |
| **Duplicate / Near-Dup Rows** | Augmented or scraped duplicates split across train and test | Deduplicate by content hash or perceptual hash *before* splitting |

## 2. Point-in-Time `ASOF JOIN` with DuckDB

Prevent future-state leakage when joining slowly changing customer profiles to historical label events:

```sql
SELECT l.event_id, l.customer_id, l.label_ts, f.credit_score_snapshot
FROM labels AS l
ASOF LEFT JOIN customer_features AS f
  ON l.customer_id = f.customer_id
 AND l.label_ts >= f.effective_ts;
```

## 3. `pandera.polars` Contracts at Every Boundary

- Set `strict = True` to reject unexpected upstream columns and `coerce = False` on ID/timestamp columns to catch silent `int64 -> float64` or string-date regressions immediately.
- Add distribution sanity checks (`pa.Check(lambda s: s.null_count() / len(s) < 0.05)`) so a broken upstream sensor feeding 90% nulls aborts training instead of quietly training a constant predictor.

## 4. Content-Addressed Data Lineage (DVC & lakeFS)

- **Local / Medium Scale (`DVC`)**: Define `dvc.yaml` stages (`prepare -> featurize -> train -> evaluate`) with explicit `deps:` and `outs:`. `dvc repro` skips unchanged stages via content hashes and guarantees every `metrics.json` traces to exact input file MD5s.
- **S3 / Object Lake Scale (`lakeFS`)**: Branch raw/curated buckets (`lakefs://repo/exp-2026-04/`), commit immutable input snapshots before training, and store the `lakefs_commit_id` inside the MLflow/W&B run metadata alongside `git rev-parse HEAD` and `sha256sum uv.lock`.
