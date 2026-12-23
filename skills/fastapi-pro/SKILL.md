---
name: fastapi-pro
description: Build resilient async APIs with FastAPI, Pydantic V2, SQLAlchemy 2.0 async, and asyncpg. Covers event-loop protection, connection pool sizing, lifespan disposal, OpenAPI 3.1, and ASGI testing.
---

# FastAPI, AsyncPG & High-Throughput ASGI Engineering

FastAPI makes spinning up an endpoint take two minutes and taking down your entire worker pool under concurrency take two seconds. One synchronous `requests.post()`, one unindexed lazy relationship triggering `MissingGreenlet`, or four Uvicorn workers each configured with `pool_size=30` against a 100-connection Postgres server will lock up every in-flight client simultaneously.

## 1. Boundary Scope & Activation
- **Activate For**: FastAPI services, Starlette/Uvicorn ASGI lifecycles, Pydantic V2 validation models, SQLAlchemy 2.0 `AsyncSession` + `asyncpg` repositories, WebSockets, and OpenAPI 3.1 schemas.
- **Skip / Hand Off**: Pure Python CLI/library code (`python-pro`), heavy PostgreSQL index/EXPLAIN tuning (`database-postgresql-performance-optimization`), or browser Playwright testing (`playwright-cli`).

## 2. Veteran Mental Model: Single-Loop Pipe + Explicit Transaction Envelope

Treat an ASGI worker as a single cooperative relay pipe: **no synchronous socket, disk fsync, or CPU loop >2ms may run directly inside an `async def` route**. Simultaneously, treat every database session as a tight transaction envelope whose connection count obeys:

$$\text{Workers} \times (\text{pool\_size} + \text{max\_overflow}) \le 0.8 \times \text{PostgreSQL max\_connections}$$

Never hold a database connection open while awaiting an external third-party HTTP webhook; commit or release the session first, then call the remote service.

## 3. Production War Stories & Failure Modes
1. **`MissingGreenlet` Post-Commit Bomb**: Leaving SQLAlchemy's default `expire_on_commit=True` causes Pydantic serialization after `await session.commit()` to touch expired attributes, triggering forbidden implicit synchronous I/O inside asyncio. Always set `expire_on_commit=False` on `async_sessionmaker`.
2. **`Task attached to a different loop` in CI**: Instantiating `create_async_engine()` at import time binds pool futures to whatever loop existed first; when `pytest-asyncio` spins a fresh loop per test, the second test explodes. Scope test loops cleanly or use `NullPool` in test fixtures.
3. **Vanishing `BackgroundTasks`**: FastAPI's `BackgroundTasks` runs inside the web worker after sending the HTTP body—an OOM kill or rolling deploy silently drops queued work. Restrict `BackgroundTasks` to disposable telemetry; route billing, emails, and webhooks through a transactional outbox or durable worker queue.
4. **PgBouncer Transaction-Mode Collisions**: `asyncpg` caches prepared statements by default, crashing behind PgBouncer in `transaction` pooling mode unless `connect_args={"statement_cache_size": 0}` is passed.

## 4. 2026–2040 ASGI & Contract Standards
- **Lifespan Resource Ownership**: Initialize shared `httpx.AsyncClient` and verify DB readiness inside `@asynccontextmanager async def lifespan(app)` and call `await engine.dispose()` + `await http.aclose()` on shutdown.
- **Pydantic V2 Rust Throughput**: Pre-compile `TypeAdapter(list[ItemOut])` at module level for bulk responses, enforce `ConfigDict(extra="forbid")` on ingress payloads against mass assignment, and separate `*Create`/`*Out` schemas strictly.
- **RFC 9457 Problem Details & OpenTelemetry**: Emit `application/problem+json` envelopes tagged with trace correlation IDs and OpenAPI 3.1 examples rather than leaking raw tracebacks.

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/v1/orders", tags=["orders"])

@router.get("/{order_id}", response_model=OrderOut)
async def get_order(order_id: str, db: AsyncSession = Depends(get_db)) -> OrderOut:
    stmt = select(OrderModel).where(OrderModel.id == order_id)
    order = (await db.execute(stmt)).scalar_one_or_none()
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return OrderOut.model_validate(order)
```

## 5. Deep Reference Guides
- Pool sizing math, `lifespan` disposal, `MissingGreenlet` prevention, and PgBouncer flags: [references/sqlalchemy-async-pooling.md](references/sqlalchemy-async-pooling.md)
- Pydantic V2 `TypeAdapter`, RFC 9457 errors, auth dependencies, and `ASGITransport` tests: [references/pydantic-v2-and-security.md](references/pydantic-v2-and-security.md)

## 6. Verification Gates & Commands
```bash
pytest tests/ -v -m asyncio
python -c "from app.main import app; spec = app.openapi(); assert spec['openapi'].startswith('3.1')"
```
- **Pass Criteria**: All `httpx.ASGITransport` integration tests pass without `RuntimeWarning: coroutine was never awaited`, OpenAPI 3.1 schema validates cleanly, and zero sync I/O (`requests`, `time.sleep`) exists inside `async def` handlers.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Lock down worker topology (Uvicorn/Gunicorn count vs PgBouncer), auth dependency boundaries, idempotency guarantees, and whether background work needs durable persistence before creating routes.
- **Post-Incident `/learn`**: Capture `asyncpg` driver quirks, loop-mismatch pytest configurations, or Pydantic validation bottlenecks into `learning_proposal.md` for team-wide reuse.
- **Deep `/boost`**: Invoke `/boost` when diagnosing p99 tail-latency spikes under load, connection-pool starvation deadlocks, or subtle Starlette streaming middleware backpressure bugs.
- **Cross-Domain `/automatic-choose-skills`**: Delegate core Python packaging to `python-pro`, PostgreSQL index analysis to `database-postgresql-performance-optimization`, OpenAPI docs to `software-api-documentation-openapi`, and OWASP API checks to `appsec-owasp-audit`.
