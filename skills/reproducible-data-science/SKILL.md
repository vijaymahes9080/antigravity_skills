---
name: reproducible-data-science
description: Reproducible data science workflows, converting Jupyter notebooks to tested Python modules, deterministic random seeds, dataset schema validation with Great Expectations/Pydantic, and pipeline automation.
---

# Master Reproducible Data Science & Statistical Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Data Science & Scientific Computing
- **Target Roles**: Data Scientist, Scientific Computing Specialist, ML Pipeline Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "reproducible data science", "convert jupyter notebook", "dataset quality", "data validation", "statistical analysis", "pandas polars pipeline".
- **Contextual Inferences**: Repositories with `.ipynb` files, Pandas/Polars scripts, or ML training pipelines requiring deterministic execution.
- **Chained Predecessors**: `task-decomposition`.
- **Explicit Exclusions**:
  - Do NOT use for frontend/CSS work or quick one-off exploratory prints where reproducibility is not needed.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Environment, Git & Artifact Discovery
- Inspect installed data stack, git status, and locate notebooks/datasets non-destructively:
  ```bash
  python -c "import pandas, numpy, sklearn; print('Core DS stack verified')" 2>/dev/null || echo "DS libs missing"
  find . -name "*.ipynb" -o -name "*.parquet" -o -name "*.csv" 2>/dev/null
  git status --short
  ```
- Use `search_web` when migrating between Pandas/Polars/Pandera versions to confirm exact API signatures.

### Step 2: Notebook Deconstruction & Schema Validation
- Extract notebook cells into modular, single-responsibility functions under `src/data/`, `src/features/`, `src/models/`.
- Enforce runtime schema contracts with Pandera or Pydantic before transformations:
  ```python
  import pandera as pa
  from pandera.typing import Series

  class CustomerSchema(pa.DataFrameModel):
      customer_id: Series[int] = pa.Field(unique=True, ge=1)
      age: Series[int] = pa.Field(ge=18, le=120)
      total_spend: Series[float] = pa.Field(ge=0.0)

      class Config:
          strict = True
          coerce = True
  ```

### Step 3: Deterministic Seeding & Leakage Prevention
- Set fixed seeds (`random.seed(42)`, `np.random.seed(42)`, `torch.manual_seed(42)`) from `config.yaml`.
- Fit scalers, imputers, and encoders **only** on training splits—never on the full dataset.

## 4. Efficiency, Effectiveness & Creativity
- **Polars / DuckDB for Scale**: Switch from Pandas to Polars or DuckDB for multi-GB datasets to eliminate GIL and memory bottlenecks.
- **Immutable Raw Data**: Never mutate raw input files in-place; write processed outputs to versioned directories and redact/hash PII.

## 5. Verification Gates & Quality Standards
- **Pipeline Test Gate**:
  ```bash
  pytest tests/test_data_pipeline.py -v
  ```
- **Determinism Gate**: Two consecutive CLI runs (`python -m src.pipeline --step train`) with the same seed produce identical metrics.

## 6. Anti-Patterns & Edge Cases
- **Out-of-Order Notebook State**: Relying on hidden global state from manual cell execution instead of linear, tested Python modules.
- **Data Leakage**: Fitting `StandardScaler` or target encoding before `train_test_split()`.
