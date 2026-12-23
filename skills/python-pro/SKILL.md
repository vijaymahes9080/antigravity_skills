---
name: python-pro
description: Master Python 3.12–3.14+ engineering, free-threading (PEP 703/779), PEP 695 native generics, PEP 750 t-strings, structured asyncio TaskGroups, uv workspaces, ruff, pyright/mypy, and pytest.
---

# Modern Python Systems & Runtime Craft

A Python service rarely fails because a developer forgot `list` comprehension syntax—it fails at 2 AM because an unawaited background task got garbage-collected mid-flight, an unported C-extension quietly re-enabled the GIL on a `3.14t` worker, or an `asyncio.gather()` call left zombie coroutines holding database locks after the first task blew up.

## 1. Boundary Scope & Activation
- **Activate For**: Python 3.12–3.14+ services, CLI tools, SDKs, `pyproject.toml`/`uv.lock` workspaces, `asyncio` pipelines, PEP 695 typing refactors, PEP 750 `t`-strings, and `pytest` suites.
- **Skip / Hand Off**: Delegate HTTP/ASGI database routing to `fastapi-pro`, ML model evaluation to `reproducible-data-science`, and raw SQL query tuning to `database-postgresql-performance-optimization`.

## 2. Veteran Mental Model: Core-Shell Isolation + Concurrency Taxonomy

Keep domain rules in pure, synchronous, side-effect-free functions ("the core") and push HTTP, disk, and subprocess I/O to a thin outer shell. Before touching `async` or threads, classify the bottleneck:
- **Network / I/O Fan-out**: `asyncio.TaskGroup` with explicit `asyncio.timeout(...)` envelopes and `except*` `ExceptionGroup` handlers.
- **Legacy Blocking Sync Drivers**: Bounded `asyncio.to_thread()` behind a `Semaphore`—never unbounded, or you saturate the default thread pool.
- **CPU-Bound Pure Python (3.14t+)**: `threading` on free-threaded builds (`uv venv --python 3.14t`), verifying `sys._is_gil_enabled() is False` after all third-party imports.
- **CPU-Bound on Standard GIL Builds**: `ProcessPoolExecutor`, `concurrent.interpreters` (3.14+), or native Rust/C extensions (`PyO3`).

## 3. Production War Stories & Failure Modes
1. **The Disappearing Background Task**: Scheduling `asyncio.create_task(send_webhook())` without storing a strong reference lets CPython's cycle/refcount GC destroy the coroutine mid-await because the loop retains only a weak ref. Keep a module-level `set[asyncio.Task]` with `task.add_done_callback(tasks.discard)`.
2. **Silent GIL Re-Activation on `python3.13t`/`3.14t`**: Importing a single compiled wheel that lacks `Py_MOD_GIL_NOT_USED` drops the entire interpreter back into GIL serialization without raising an exception, obliterating multi-core throughput benchmarks.
3. **Half-Initialized Circular Imports & `except Exception:` Swallowing Cancellation**: Catching broad `Exception` without re-raising `asyncio.CancelledError` (or trapping `BaseException`) breaks structured cancellation during pod shutdowns.
4. **Unsafe Deserialization & Path Joins**: `pickle.loads()`, `yaml.load()` without `SafeLoader`, and naive `base / user_path` joins (`../` escapes) are remote-code and filesystem traps; enforce Pydantic/JSON parsing and `Path.resolve().is_relative_to(base)`.

## 4. 2026–2040 Python Invariants & Idioms
- **PEP 695 & PEP 649/749**: Write `def first[T](items: Sequence[T]) -> T:` and `type TenantId = str` directly; drop `TypeVar` boilerplate and `from __future__ import annotations` shims on 3.12+ targets.
- **PEP 750 `t`-Strings (Python 3.14+)**: Use `Template` literals (`t"SELECT * FROM users WHERE id = {uid}"`) for SQL, HTML, and shell DSLs so static text and interpolated bindings stay structurally separated before sanitization.
- **`uv` Deterministic Supply Chain**: Pin Python versions (`uv python pin`), lock dependencies via `uv.lock`, deploy with `uv sync --locked`, and isolate ad-hoc ops scripts via PEP 723 `# /// script` headers (`uv run`).

```python
import asyncio
from collections.abc import Sequence

type OrderId = str

async def hydrate_orders(ids: Sequence[OrderId]) -> list[dict[str, str]]:
    async with asyncio.timeout(3.0):
        try:
            async with asyncio.TaskGroup() as tg:
                tasks = [tg.create_task(_load_order(oid)) for oid in ids]
            return [t.result() for t in tasks]
        except* KeyError as missing:
            raise LookupError(f"Missing {len(missing.exceptions)} orders") from missing
```

## 5. Deep Reference Guides
- Concurrency matrices, `TaskGroup` cancellation semantics, and free-threading (`3.14t`) safety checks: [references/free-threading-and-concurrency.md](references/free-threading-and-concurrency.md)
- PEP 695 typing, PEP 750 `t`-strings, `uv` lockfile workflows, and CI commands: [references/typing-packaging-and-uv.md](references/typing-packaging-and-uv.md)

## 6. Verification Gates & Commands
```bash
uv run ruff check --select E,F,I,UP,B,ASYNC,S src/ tests/
uv run mypy src/ --strict
uv run pytest tests/ -v --cov=src
```
- **Pass Criteria**: Zero `ruff` warnings (including `ASYNC` and `S` security rules), zero `mypy --strict` or `pyright` errors, and 100% passing `pytest` suite with no unawaited coroutine warnings (`PYTHONASYNCIODEBUG=1`).

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Before scaffolding a Python package or concurrency layer, clarify target CPython build (`3.12`/`3.13` GIL vs `3.14t` free-threaded), pure-sync vs `asyncio` boundary, and packaging topology (`uv` workspace vs single wheel).
- **Post-Incident `/learn`**: Whenever a flaky `pytest-asyncio` loop mismatch, C-extension ABI snag, or Ruff rule exception occurs, record the invariant in `learning_proposal.md` or project rules so future runs avoid repeating the diagnosis.
- **Deep `/boost`**: Escalate to `/boost` when hunting subtle reference cycles, multi-interpreter state leaks, or race conditions exposed under `python3.14t`.
- **Cross-Domain `/automatic-choose-skills`**: Hand off FastAPI ASGI routing to `fastapi-pro`, container image hardening to `docker-containerization`, and deep security audits to `appsec-owasp-audit`.
