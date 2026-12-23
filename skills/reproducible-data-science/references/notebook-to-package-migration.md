# Notebook-to-Package Migration & Deterministic Seeding

## 1. Deconstructing `.ipynb` State Machines

Never convert a notebook with blind `jupyter nbconvert --to script` and ship the resulting 900-line script. Refactor intentionally:

1. **Audit Side Effects & Hidden State**: Identify cells mutating shared globals, relying on relative working directories, or downloading unpinned external URLs.
2. **Extract Pure Functions into Layers**:
   - `src/io/`: Schema-checked readers (`Polars`/`DuckDB`) reading immutable raw paths or DVC/lakeFS refs.
   - `src/features/`: Pure transformations accepting explicit cutoff timestamps and returning new frames (zero in-place global mutations).
   - `src/models/`: `sklearn.pipeline.Pipeline` / PyTorch modules taking typed dataclass or Pydantic configs.
   - `src/cli.py`: Single deterministic entrypoint (`typer` or `argparse`) wired to `dvc.yaml` or CI.
3. **Strip Notebook Outputs**: Configure `nbstripout` in `.pre-commit-config.yaml` so exploratory notebooks kept for documentation never bloat Git diffs with megabytes of Base64 PNGs.

## 2. `uv` Lockfile & Environment Discipline

```bash
uv init --package my-ml-project
uv add polars duckdb pandera scikit-learn
uv add --dev pytest ruff nbstripout
uv lock
uv run --frozen pytest
```

- Commit `pyproject.toml` and `uv.lock` together.
- In CI and production containers, always pass `--frozen` (or `--locked`) so dependency resolution never silently drifts between Tuesday and Friday.

## 3. Complete Multi-Layer Deterministic Seeding

Legacy `np.random.seed(42)` mutates global state unpredictably across libraries. Prefer explicit `np.random.Generator(np.random.PCG64(seed))` where possible, and lock all global framework RNGs + BLAS threads at startup:

```python
import os
import random
import numpy as np


def lock_determinism(seed: int = 42, strict_single_thread: bool = False) -> np.random.Generator:
    os.environ["PYTHONHASHSEED"] = str(seed)
    if strict_single_thread:
        os.environ.setdefault("OMP_NUM_THREADS", "1")
        os.environ.setdefault("MKL_NUM_THREADS", "1")
        os.environ.setdefault("POLARS_MAX_THREADS", "1")

    random.seed(seed)
    np.random.seed(seed)

    try:
        import torch
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
        torch.use_deterministic_algorithms(True, warn_only=True)
        torch.backends.cudnn.deterministic = True
        torch.backends.cudnn.benchmark = False
    except ImportError:
        pass

    return np.random.Generator(np.random.PCG64(seed))
```
