# Python Concurrency, Free-Threading (`3.14t`) & Structured Async

## 1. Concurrency Selection Matrix

| Workload Profile | Primary Mechanism | Why | Escape Hatch / Trap |
| :--- | :--- | :--- | :--- |
| High-fanout network I/O (HTTP, DB, RPC) | `asyncio.TaskGroup` | Deterministic structured lifetime; sibling cancellation on first failure | Never call blocking `requests`, `time.sleep`, or unported sync drivers on the loop |
| Mixed legacy sync I/O inside async | `asyncio.to_thread()` with bounded `Semaphore` | Offloads blocking syscalls without starving the event loop | Unbounded `to_thread` exhausts the default `ThreadPoolExecutor` (`min(32, os.cpu_count() + 4)`) |
| Pure Python CPU loops (3.14t+) | `threading` / `ThreadPoolExecutor` on free-threaded build | PEP 703/779 removes GIL contention across cores | Verify `sys._is_gil_enabled() is False`; importing a C-extension without `Py_MOD_GIL_NOT_USED` silently re-enables the GIL at runtime |
| CPU-heavy on standard GIL Python (3.12–3.14) | `ProcessPoolExecutor` or Rust/Cython (`PyO3`/`maturin`) | True multi-core parallelism without GIL serialization | Pickling large args between processes can exceed compute time; pass shared memory (`multiprocessing.shared_memory`) or Arrow buffers |

## 2. `asyncio.TaskGroup` & `except*` Mastery

Prefer `asyncio.TaskGroup` over bare `asyncio.gather()` for all new concurrent orchestration:
- If any child task raises (other than `CancelledError`), `TaskGroup` cancels all surviving sibling tasks, awaits their teardown, and raises an `ExceptionGroup`.
- Use `except*` to handle partial domain failures cleanly without swallowing `asyncio.CancelledError`:

```python
import asyncio
from collections.abc import Sequence

async def fetch_batch(urls: Sequence[str]) -> list[bytes]:
    async with asyncio.timeout(5.0):
        try:
            async with asyncio.TaskGroup() as tg:
                tasks = [tg.create_task(_fetch_one(u)) for u in urls]
            return [t.result() for t in tasks]
        except* TimeoutError as eg:
            raise RuntimeError(f"{len(eg.exceptions)} upstream timeouts") from eg
```

### Cancellation Hygiene Rules
- Never write `except Exception:` that swallows `BaseException` or fails to re-raise `asyncio.CancelledError`.
- Always bound outbound calls with `asyncio.timeout(seconds)` (Python 3.11+); an unbounded `await` holds sockets and memory indefinitely during upstream brownouts.
- Store strong references to fire-and-forget tasks (`background_tasks.add(task); task.add_done_callback(background_tasks.discard)`), because the event loop only holds weak references and GC can destroy unawaited tasks mid-flight.

## 3. Free-Threading (`python3.13t` / `python3.14t`) Guardrails

1. **Check GIL Status at Startup**:
   ```python
   import sys
   is_free_threaded = hasattr(sys, "_is_gil_enabled") and not sys._is_gil_enabled()
   ```
2. **Thread-Safety Audit**: Free-threading removes the accidental atomicity that the GIL provided for compound operations on shared `dict`/`list` attributes. Guard shared mutable state with `threading.Lock` or `queue.Queue`, or isolate state per thread.
3. **Subinterpreters (`interpreters` / PEP 734)**: For isolated plugin execution with independent module globals in a single process, evaluate Python 3.14's `concurrent.interpreters` instead of spawning full OS processes.
