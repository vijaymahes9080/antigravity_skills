---
name: fastapi-pro
description: Build high-performance async APIs with FastAPI, SQLAlchemy 2.0 async, and Pydantic V2. Master microservices, WebSockets, background tasks, and OpenAPI 3.1 documentation.
---

# Master FastAPI & Async API Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Software Development & Backend Engineering
- **Target Roles**: Backend API Developer, Python Developer, Full-Stack Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "fastapi", "async python api", "sqlalchemy async", "pydantic v2", "build rest api in python", "openapi 3.1".
- **Contextual Inferences**: Repositories containing `fastapi`, `uvicorn`, `pydantic`, or `sqlalchemy` in `pyproject.toml` or `requirements.txt`.
- **Chained Predecessors**: `task-decomposition`, `repo-audit`.
- **Explicit Exclusions**:
  - Do NOT use for synchronous Django/Flask monolithic template apps or non-Python backends (Node.js, Go, Spring Boot).

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Environment & Dependency Verification
- Verify Python 3.11+, core async stack, and live ASGI server health:
  ```bash
  python -c "import fastapi, pydantic, sqlalchemy; print(fastapi.__version__, pydantic.__version__, sqlalchemy.__version__)"
  uv pip list --outdated 2>/dev/null || pip list --outdated
  ```
- Use `search_web` when integrating new FastAPI/Pydantic V2/SQLAlchemy 2.0 features or checking breaking changes in Starlette/Uvicorn releases.

### Step 2: Pydantic V2 Schemas & Validation
- Define strict request/response models in `schemas/` using `model_config = ConfigDict(from_attributes=True)`.
- Enforce business rules with `@field_validator` and `@model_validator(mode="after")`.
- Always specify `response_model=...` on routes to prevent accidental data leakage (e.g., password hashes).

### Step 3: Async Database & Lifespan Management
- Initialize `create_async_engine(..., pool_pre_ping=True)` and `async_sessionmaker` inside FastAPI `lifespan` context manager.
- Inject `AsyncSession` via `Depends(get_db)` with `async with session_factory() as session:`.

### Step 4: Non-Blocking Routers & Background Tasks
```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/items", tags=["items"])

@router.get("/", response_model=list[ItemResponse])
async def list_items(limit: int = 100, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(ItemModel).limit(min(limit, 500)))
    return result.scalars().all()
```

## 4. Efficiency, Effectiveness & Creativity
- **Zero Event-Loop Blocking**: Offload unavoidable synchronous libraries (e.g., legacy PDF/image/CPU-bound calls) via `await asyncio.to_thread(fn, *args)`.
- **In-Process Async Testing**: Use `httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")` to test endpoints without spinning up a live Uvicorn server.

## 5. Verification Gates & Quality Standards
- **Async Test Gate**:
  ```bash
  pytest tests/ -v -m asyncio
  ```
- **OpenAPI 3.1 Schema Gate**:
  ```bash
  python -c "from main import app; import json; print('OpenAPI paths:', len(app.openapi()['paths']))"
  ```
- **Status Code Gate**: Endpoints return accurate HTTP status codes (`200`, `201`, `400`, `404`, `422`).

## 6. Anti-Patterns & Edge Cases
- **Sync I/O in `async def`**: Calling `requests.get()` or `time.sleep()` inside an `async def` route blocks the entire Uvicorn event loop.
- **`Task attached to a different loop`**: Ensure the SQLAlchemy async engine is created within the active event loop / `lifespan`, not at module import time in a different loop.
- **CORS Misconfiguration**: Never combine `allow_origins=["*"]` with `allow_credentials=True` in production.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Strict Boundary Typing**: Validate inputs and serialize outputs with Pydantic V2 contracts; keep routers thin, business logic pure, and async DB sessions properly scoped (`SQLAlchemy 2.0` async).
- **Never Block the Event Loop**: Offload CPU-heavy or legacy sync IO to worker pools/queues—one blocking call stalls every concurrent request.
- **Production Readiness**: Wire OpenAPI 3.1 examples, structured correlation IDs, graceful shutdown hooks, and strict auth/rate-limit dependencies from day one.
