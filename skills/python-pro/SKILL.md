---
name: python-pro
description: Master Python 3.12+ and Python 3.13 features, modern type hinting (PEP 695 type parameter syntax), async/await concurrency, high-performance package management with uv, and pytest suites.
---

# Master Modern Python (3.12+/3.13) Architecture & Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Software Development & Backend Architecture
- **Target Roles**: Python Developer, Backend Engineer, Data Platform Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "python", "modern python", "python 3.12", "python type hints", "uv package manager", "pytest", "asyncio python", "structural pattern matching".
- **Contextual Inferences**: Repositories with `pyproject.toml`, `requirements.txt`, or Python virtual environments.
- **Chained Predecessors**: `task-decomposition`, `repo-audit`.
- **Explicit Exclusions**:
  - Do NOT use for pure JS/TS, Go, Rust, or C/C++ tasks without Python, or basic bash scripting where Python is unavailable.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Runtime, Virtualenv & Dependency Inspection
- Verify Python version (`>=3.11` for `TaskGroup`, `>=3.12` for PEP 695), active virtualenv, and project config:
  ```bash
  python --version; which python 2>/dev/null || where.exe python
  cat pyproject.toml 2>/dev/null || cat requirements.txt 2>/dev/null
  ```
- Use `search_web` to check Python 3.12/3.13 PEPs, `uv` CLI flags, or breaking changes in `ruff`/`mypy`/`pytest` plugins.

### Step 2: Modern Typing (PEP 695) & Structured Concurrency
- Use native generic syntax (`def first[T](items: list[T]) -> T:`), `type` aliases, `match/case`, and `asyncio.TaskGroup`:
  ```python
  import asyncio
  from typing import Sequence

  type UserID = int
  type UserRecord = dict[str, str | int]

  async def fetch_profile(user_id: UserID) -> UserRecord:
      await asyncio.sleep(0.01)
      return {"id": user_id, "name": f"User_{user_id}"}

  async def fetch_all_users(user_ids: Sequence[UserID]) -> list[UserRecord]:
      async with asyncio.TaskGroup() as tg:
          tasks = [tg.create_task(fetch_profile(uid)) for uid in user_ids]
      return [t.result() for t in tasks]
  ```

### Step 3: Lint, Type-Check & Test
- Use `uv` for fast environment/dependency resolution, `ruff` for linting/formatting, `mypy --strict`, and `pytest`:
  ```bash
  ruff check src/
  mypy src/ --strict
  pytest tests/ -v
  ```

## 4. Efficiency, Effectiveness & Creativity
- **`uv` Speedups**: Use `uv venv` and `uv pip install` / `uv sync` for 10x–100x faster dependency resolution.
- **`except*` ExceptionGroups**: Handle partial failures in `asyncio.TaskGroup` cleanly with `except* ValueError as eg:`.

## 5. Verification Gates & Quality Standards
- **Type Gate**: Zero errors under `mypy src/ --strict` (or `pyright`).
- **Lint Gate**: Zero errors under `ruff check src/`.
- **Test Gate**: 100% passing `pytest tests/ -v`.

## 6. Anti-Patterns & Edge Cases
- **Unsafe Deserialization**: Never use `pickle.loads()` on untrusted input; use `json` or Pydantic.
- **Path Traversal**: Always validate user-supplied paths with `Path.resolve().is_relative_to(base_dir)`.
- **Legacy Shims**: Avoid `six` or `from __future__ import` boilerplate when targeting Python 3.12+.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Clarity & Modern Ergonomics**: Use Python 3.12+/3.13 typing (PEP 695), dataclasses/Pydantic, `pathlib`, `uv` lockfiles, and `ruff`+`pyright`/`mypy` gates—explicit beats clever every time.
- **Structured Concurrency**: Use `asyncio.TaskGroup`, proper cancellation, and multiprocessing/native extensions for CPU-bound work instead of fighting the GIL blindly.
- **Clean Architecture**: Isolate pure core logic from IO so unit tests stay blazing fast and codebases stay readable a decade later.
