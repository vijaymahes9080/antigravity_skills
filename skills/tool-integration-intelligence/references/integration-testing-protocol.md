# Integration Testing & Optimization Protocol

## 1. Verification & Testing Sequence
1. **CLI / Runtime Probe**: Verify binary exists and version matches (`<tool> --version`, `Test-NetConnection`).
2. **Auth Probe**: Run non-destructive read-only identity check (e.g., `gh auth status`, `/me` endpoint).
3. **Capability Discovery**: List actual tools/schemas exposed by the server or API.
4. **Safe Functional Test**: Execute a read-only or idempotent dry-run operation.
5. **Never Assume**: Never claim an integration is operational merely because its config file exists.

## 2. Performance & Cost Optimization
- **Connection Pooling & Batching**: Reuse HTTP/DB connections; batch bulk reads/writes.
- **Resilience**: Exponential backoff with jitter, circuit breakers, rate-limit header awareness, and strict timeouts.
- **Efficiency**: Async/parallel execution for independent calls, payload/token trimming, and tool-call deduplication.
- **Benchmark Rule**: Never claim optimization without before/after measurements.
