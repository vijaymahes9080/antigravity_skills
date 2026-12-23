# SQLAlchemy 2.0 Async, `asyncpg` Pooling & Event-Loop Hygiene

## 1. Connection Pool Sizing Formula

Every Uvicorn/Gunicorn worker process owns an independent `AsyncAdaptedQueuePool`:

$$\text{Max DB Connections} = N_{\text{workers}} \times (\text{pool\_size} + \text{max\_overflow})$$

- **Hard Invariant**: Keep `Max DB Connections <= 0.8 * postgres_max_connections` (leaving headroom for migrations, admin sessions, and replicas).
- Example: 4 Uvicorn workers against a Postgres instance with `max_connections = 100` -> set `pool_size=10`, `max_overflow=10` per worker ($4 \times 20 = 80$ max).
- Always enable:
  - `pool_pre_ping=True` (detects half-open TCP sockets dropped by NAT/load balancers).
  - `pool_recycle=1800` (proactively rotates long-lived sockets).
  - `pool_timeout=10` (fails fast with backpressure instead of hanging indefinitely).

## 2. FastAPI `lifespan` & `MissingGreenlet` Prevention

```python
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from fastapi import FastAPI
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

engine = create_async_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=10,
    pool_timeout=10,
    pool_recycle=1800,
    pool_pre_ping=True,
)
SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

@asynccontextmanager
async def lifespan(_app: FastAPI) -> AsyncIterator[None]:
    yield
    await engine.dispose()

async def get_db() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
```

### Top 4 Async SQLAlchemy Failure Modes
1. **`MissingGreenlet` on attribute access**: Caused by `expire_on_commit=True` (the default) or lazy-loading a relationship. Set `expire_on_commit=False` and explicitly load relationships with `selectinload()` / `joinedload()`.
2. **`Task attached to a different loop` in pytest**: A module-level `engine` created under loop A is reused by test function running on loop B. Fix by using a session-scoped event loop (`asyncio_default_fixture_loop_scope = "session"` in `pytest-asyncio`) or disposing/recreating the engine per test loop with `NullPool`.
3. **Holding a DB connection across external HTTP calls**: Never `await httpx_client.get(...)` while an `AsyncSession` transaction is open; fetch external data first or commit before making remote calls so slow third parties do not exhaust the DB pool.
4. **PgBouncer transaction-pooling prepared statement collisions**: When running `asyncpg` behind PgBouncer in `transaction` mode, pass `connect_args={"statement_cache_size": 0}` to `create_async_engine`.
