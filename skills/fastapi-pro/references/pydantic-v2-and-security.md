# Pydantic V2 Performance, Boundary Contracts & API Hardening

## 1. Fast Validation & Serialization Patterns

- **Pre-compile `TypeAdapter` for collections**: Calling `TypeAdapter(list[ItemOut])` inside a route handler rebuilds the Rust validator on every request. Instantiate `ITEMS_ADAPTER = TypeAdapter(list[ItemOut])` once at module scope.
- **Avoid double-serialization**: When returning massive pre-validated or raw JSON payloads from Postgres (`jsonb`), return `Response(content=raw_json, media_type="application/json")` or stream with `StreamingResponse` + SQLAlchemy `stream_scalars()` (`yield_per(500)`).
- **Strict Boundary Separation**:
  - `*Create` / `*Update` input schemas: `model_config = ConfigDict(extra="forbid")` to reject unexpected fields (mass-assignment defense).
  - `*Out` response schemas: `model_config = ConfigDict(from_attributes=True)` and explicit field allowlists—never return ORM objects directly.

## 2. RFC 9457 Problem Details & Correlation IDs

Standardize error responses across all endpoints instead of leaking raw tracebacks or inconsistent `detail` strings:
```python
from fastapi import Request
from fastapi.responses import JSONResponse

async def problem_exception_handler(request: Request, exc: DomainError) -> JSONResponse:
    return JSONResponse(
        status_code=exc.status_code,
        media_type="application/problem+json",
        content={
            "type": f"https://errors.example.com/{exc.code}",
            "title": exc.title,
            "status": exc.status_code,
            "detail": exc.safe_message,
            "instance": str(request.url.path),
            "trace_id": getattr(request.state, "trace_id", None),
        },
    )
```

## 3. Dependency Injection & Security Checklist

1. **Per-Route Auth Dependencies**: Use `Annotated[CurrentUser, Depends(require_user)]` and explicit scope dependencies (`Depends(require_role("admin"))`) rather than ad-hoc checks inside handler bodies.
2. **Lifespan Cleanup for HTTP Clients**: Share a single `httpx.AsyncClient` stored on `app.state.http` (initialized and `aclose()`d in `lifespan`) to reuse TLS/HTTP2 connection pools.
3. **`BackgroundTasks` Durability Rule**: `BackgroundTasks` runs in-process after response flush and is lost on OOM/SIGKILL/rollout. Only use it for best-effort telemetry/cache warming; route billing, webhooks, and emails through a durable queue or transactional outbox.
4. **In-Process Test Harness**: Pair `httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test")` with `app.dependency_overrides[get_db]` for fast deterministic CI without live port binding.
