---
name: reproducible-data-science
description: Reproducible data science workflows, converting Jupyter notebooks into tested Python modules, uv lockfiles, Polars/DuckDB deterministic pipelines, Pandera schema contracts, and DVC/lakeFS data lineage.
---

# Reproducible Data Science & Statistical Engineering

## Core Mental Model: The Content-Addressed Experiment DAG

An analysis or ML experiment is only scientifically valid if `(git_commit, uv_lock_hash, data_content_digest, seed_tree, thread_topology)` forms a pure function whose output tables, figures, and metrics regenerate bit-for-bit on any clean host years later. Notebooks are scratchpads for discovery—never production pipelines. Graduate validated logic into typed Python modules, enforce Pandera contracts at every dataframe boundary, and isolate train/validation/test splits *before* touching a single imputer, scaler, or target encoder.

## Activation & Scope Boundaries

- **Activate for**: Refactoring `.ipynb` notebooks into modular Python packages, eliminating data leakage, enforcing Polars/Pandas/Arrow schema contracts (Pandera), deterministic RNG & thread seeding, `uv` environment pinning, and DVC/lakeFS experiment lineage.
- **Route elsewhere**:
  - Production lakehouses, Apache Iceberg v3, Flink/Kafka streaming, and dbt marts -> [`data-engineering-pipelines`](../data-engineering-pipelines/SKILL.md).
  - Model explainability (SHAP/SAEs) and demographic fairness audits -> [`explainable-ai-xai`](../explainable-ai-xai/SKILL.md).
  - General Python 3.12+/3.13 typing, async patterns, and packaging -> [`python-pro`](../python-pro/SKILL.md).
  - Comprehensive pytest mocking and edge-case test suites -> [`testing-unit-test-generation`](../testing-unit-test-generation/SKILL.md).

## 30-Year Veteran War Stories & Non-Obvious Failure Modes

1. **The Pre-Split Scaler Mirage**: A churn model hit 0.92 ROC-AUC in cross-validation and 0.61 in production because the notebook ran `KNNImputer` and `TargetEncoder` on the entire dataset before `train_test_split`, leaking future target statistics and test-distribution centroids into every training fold. Wrap all transforms inside `sklearn.pipeline.Pipeline` fit strictly on training folds.
2. **IEEE-754 Silent Precision Destruction on 18-Digit IDs**: Reading a CSV with Pandas when `account_id` had a single missing value silently promoted `int64` to `float64`, rounding every ID above `2^53` (`9,007,199,254,740,992`) and merging unrelated customers' transactions together. Explicitly pass `schema_overrides={"account_id": pl.Utf8}` or `Int64` in Polars/DuckDB and reject implicit type widening.
3. **Parallel Floating-Point Tie-Break Drift**: A clinical cohort pipeline changed selected patient counts between a 4-core laptop and a 64-core CI runner because parallel hash-aggregations in Polars/OpenBLAS summed floats in non-deterministic thread completion order. Always sort explicitly on deterministic tie-break keys before windowing or top-k cuts, and pin `POLARS_MAX_THREADS` / `OMP_NUM_THREADS=1` in strict-determinism mode.
4. **Hidden Notebook Global State**: Re-running Cell 14 after editing Cell 3 in-place mutated `df` and produced a paper figure that crashed immediately under `jupyter nbconvert --execute` in CI.

## 2026–2040 Reproducible Stack

- **Dependency Hashing (`uv`)**: Lock exact transitive wheels and hashes in `uv.lock`; execute every pipeline via `uv run --frozen python -m src.cli` so local and CI runtimes match byte-for-byte.
- **Deterministic Columnar Compute (Polars + DuckDB)**: Replace slow, mutation-prone Pandas chains with lazy Polars (`LazyFrame`) or in-process DuckDB Arrow-zero-copy SQL queries, materializing Parquet outputs with explicit `sort()` keys.
- **Boundary Contracts (`pandera.polars`)**: Validate nullability, domain ranges, unique keys, and strict column sets at ingress and egress so upstream schema drift fails loudly before corrupting model weights.
- **Data Lineage (DVC / lakeFS)**: Commit `.dvc` MD5/SHA256 pointers or lakeFS commit IDs alongside Git code SHAs; never mutate raw landing files in place.

## Execution Workflow & Verification Gates

### Step 1: Probe Environment, Notebooks & Lineage
```bash
uv run python -c "import polars, duckdb, pandera, sklearn; print('polars:', polars.__version__, 'duckdb:', duckdb.__version__)" 2>/dev/null || python -c "import pandas, numpy, sklearn; print('Core DS stack ok')"
find . -maxdepth 3 \( -name "*.ipynb" -o -name "uv.lock" -o -name "dvc.yaml" \) 2>/dev/null
git status --short
```

### Step 2: Contract-Checked, Leak-Free Pipeline Pattern
```python
import numpy as np
import pandera.polars as pa
import polars as pl
from pandera.typing.polars import LazyFrame


class RawOrderSchema(pa.DataFrameModel):
    order_id: str = pa.Field(unique=True)
    customer_id: str
    event_ts: pl.Datetime
    amount_usd: float = pa.Field(ge=0.0, le=1_000_000.0)

    class Config:
        strict = True
        coerce = False


@pa.check_types
def clean_orders(lf: LazyFrame[RawOrderSchema]) -> pl.DataFrame:
    # Deterministic sort before deduplication guarantees identical tie-breaking across threads.
    return (
        lf.sort(["order_id", "event_ts"])
        .unique(subset=["order_id"], keep="last", maintain_order=True)
        .collect()
    )
```

### Step 3: Quantitative Acceptance Gates
- **Two-Run Byte/Metric Determinism Gate**: Run `OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 uv run python -m src.train --seed 42` twice in fresh processes; assert SHA256 hashes of serialized predictions and metric JSON match identically.
- **Leakage & Split-Isolation Gate**: `pytest tests/test_leakage_and_contracts.py -v` verifies zero ID/time overlap between train and test splits and confirms preprocessors fit only on `X_train`.

## Deep References

- Read [references/notebook-to-package-migration.md](references/notebook-to-package-migration.md) for systematically decomposing messy `.ipynb` state into `src/` packages, `uv` workspace locking, and deterministic multi-framework RNG/BLAS seeding.
- Read [references/leakage-and-schema-contracts.md](references/leakage-and-schema-contracts.md) for the full leakage taxonomy (temporal, group, target, look-ahead), `pandera.polars` contracts, and DVC/lakeFS data lineage patterns.

## Workflow Command Hooks

- **`/grill-me`**: Before refactoring or designing an experiment pipeline, clarify one item at a time: (1) target determinism level (exact metric parity vs bit-identical artifacts across OS/CPU — default: bit-identical single-node predictions), (2) split axis (temporal cutoff vs grouped entity IDs vs stratified IID), (3) dataset footprint (Polars/DuckDB single-node `< 200 GB` vs distributed lakehouse), and (4) PII hashing or governance retention rules.
- **`/boost`**: Escalate when hunting subtle metric discrepancies between offline backtests and online inference, non-deterministic CUDA/cuDNN reductions, or complex time-travel feature joins without future leakage.
- **`/learn`**: Whenever a silent dtype coercion, out-of-order notebook mutation, or subtle leakage bug is uncovered, codify it as a reusable `pandera` check or `pytest` fixture before closing the task.
- **`/automatic-choose-skills`**: Hand off S3/Iceberg multi-terabyte ELT and dbt DAGs to `data-engineering-pipelines`, SHAP/fairness audits to `explainable-ai-xai`, Python packaging/async concurrency to `python-pro`, and standalone pytest coverage expansion to `testing-unit-test-generation`.
