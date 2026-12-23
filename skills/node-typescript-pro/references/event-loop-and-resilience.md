# Event-Loop Resilience, Streams, `AbortSignal` & Testing

## 1. Protecting the Single-Threaded Event Loop

1. **Zero Sync Syscalls on Hot Paths**: Ban `fs.*Sync`, `crypto.pbkdf2Sync`, and `zlib.*Sync` after server startup; they freeze every concurrent connection.
2. **Bounded Regexes & JSON Payloads**: Limit request body bytes at the HTTP parser (`bodyLimit: 1_048_576`) and guard regexes against catastrophic backtracking (ReDoS) using linear-time checks or `validator` functions.
3. **CPU-Intensive Offload**: Route image transforms, heavy crypto, or AST parsing to `worker_threads` (via `piscina`) rather than blocking the main libuv loop.

## 2. Cancellation & Stream Backpressure

Always wire `AbortSignal` through HTTP handlers, outbound `fetch` calls, and database queries so client disconnects immediately cancel upstream work:
```typescript
import { pipeline } from 'node:stream/promises';
import { createReadStream } from 'node:fs';
import { createGzip } from 'node:zlib';

export async function fetchWithTimeout(url: string, requestSignal: AbortSignal): Promise<Response> {
  const signal = AbortSignal.any([requestSignal, AbortSignal.timeout(5_000)]);
  return fetch(url, { signal });
}

export async function streamCompressed(srcPath: string, dest: NodeJS.WritableStream): Promise<void> {
  await pipeline(createReadStream(srcPath), createGzip(), dest);
}
```
- **Why `stream/promises.pipeline()`**: Unlike `.pipe()`, `pipeline()` propagates errors cleanly and destroys upstream streams on premature close, preventing file-descriptor leaks.

## 3. Request Tracing & Graceful Shutdown

- **Context Propagation**: Store `requestId` and `tenantId` in `AsyncLocalStorage` once at ingress middleware; never thread context parameters through 8 layers of service functions.
- **Clean Draining (`SIGTERM`/`SIGINT`)**:
  1. Mark `/readyz` unhealthy so load balancers stop routing new traffic.
  2. Call `server.close()` (and `closeIdleConnections()` after grace window).
  3. Flush telemetry, close DB/Redis pools, and `process.exit(0)` within the orchestrator's `terminationGracePeriodSeconds`.

## 4. Testing & Supply-Chain Gates

- Use **Vitest** (`npx vitest run`) or built-in **`node --test`** with `--experimental-test-coverage` for zero-dependency test suites.
- Enforce `npm ci --ignore-scripts` or lockfile integrity checks (`npm audit --audit-level=high`) in CI to stop postinstall supply-chain compromises.
