# Systems Architecture & Application Domains Reference

Covers CLI tools, backend services (`tokio` / `axum`), networking, distributed
systems, OS & compiler design, WebAssembly, storage engines, AI inference,
robotics/IoT, and high-throughput low-latency systems.

## 1. Domain Stack Selection Matrix

| Domain | Recommended Idiomatic Crates / Tools | Key Architectural Advice |
| :--- | :--- | :--- |
| **CLI tools** | `clap` **4.6.x**, `anyhow`, `serde`, `indicatif`, `tracing` | Support `--json` output, proper exit codes, streaming IO (`BufReader`/`BufWriter`), cross-platform paths (`std::path::PathBuf`) |
| **HTTP / REST / WebSockets** | `axum` **0.8.x**, `tokio` **1.55.x**, `tower` / `tower-http`, `serde` **1.0.230+** | Use shared `Arc` app state, `tracing` spans, explicit timeouts, request body limits, graceful shutdown (`with_graceful_shutdown`) |
| **Networking / RPC** | `tokio::net`, `tonic` (gRPC), `quinn` (QUIC), `bytes` | Frame protocols with `tokio-util::codec` or length-prefixed `BytesMut`; enforce backpressure and max frame size |
| **Databases / Storage** | `sqlx` (compile-time checked async SQL), `rusqlite`, `redb`/`sled`/RocksDB | Use connection pools with explicit timeouts; batch writes; use WAL/append-only logs + checksums for custom storage engines |
| **OS / Kernel / Systems** | `no_std`, `core`, `alloc` (optional), `bitflags`, `zerocopy` | Isolate arch-specific asm/MMIO behind clean traits; document memory maps, interrupt contexts, and lock hierarchy |
| **Compilers / DSLs** | `logos` or hand-written lexer, `winnow`/`nom`/Pratt parser, `ariadne` diagnostics | Use **interned symbols** and **arena-allocated ASTs** (index-based `Vec<Expr>`); carry `Span` byte ranges on every node |
| **WebAssembly (WASM)** | `wasm-bindgen`, `wasmtime` / WASI, `wee_alloc` (only if measured) | Minimize JS<->WASM boundary crossings; keep binary small (`opt-level = "s"/"z"`, `wasm-opt`) |
| **AI Inference & Edge** | `candle`, `ort` (ONNX Runtime), `tokenizers`, `ndarray` | Keep model weights memory-mapped (`memmap2`); batch inputs; isolate CPU/GPU execution from async network tasks |
| **Robotics / IoT** | `embassy-rs`, `zenoh`/`rumqttd`, `nalgebra`, `serialport` | Separate deterministic control loops from best-effort telemetry; enforce watchdogs and safe stop states |

---

## 2. Backend Service Design (`tokio` + `axum`)

- **Shared state**: store DB pools, HTTP clients, and config inside `#[derive(Clone)] struct AppState` (wrap non-`Clone` heavy state in `Arc`).
- **Typed extractors & validation**: deserialize into validated domain DTOs; return structured error responses via `impl IntoResponse` (never leak internal DB errors or stack traces).
- **Resilience**:
  - Graceful shutdown on `SIGINT`/`SIGTERM` draining in-flight requests.
  - Explicit per-request timeouts (`tower_http::timeout::TimeoutLayer`).
  - Request body size caps (`DefaultBodyLimit::max(...)`).
  - Concurrency limits (`ConcurrencyLimitLayer` / `Semaphore`) to shed load cleanly instead of OOMing.
- **Observability**: `tracing` + `tracing-subscriber` (JSON in prod) + `tracing-opentelemetry` / `metrics` crate.

## 3. High-Throughput & Low-Latency Patterns

- **Avoid per-request allocations**: reuse buffers, parse slices in-place (`&[u8]`, `&str`), use `Bytes` for zero-copy fan-out, and pre-size collections (`Vec::with_capacity`).
- **Single-threaded / thread-per-core vs work-stealing**: Tokio's multi-threaded scheduler is great for general IO services. For extreme microsecond-level tail-latency network proxies/databases, consider thread-per-core (`monoio`/`glommio`/`io_uring` on Linux) after measuring bottlenecks.
- **Batching & pipelining**: amortize syscalls, fsyncs, and locks across batches; avoid lock contention on global counters (use sharded/thread-local counters).

## 4. Storage Engines & Distributed Systems

- **Durability**: understand `write()` vs `fsync()` vs `fdatasync()`. Crash-safe storage requires write-ahead logging (WAL), CRC32/XXHash checksums, and atomic rename patterns (`write temp -> sync -> rename -> sync dir`).
- **Idempotency & Consensus**: design retries to be idempotent (`Idempotency-Key`, sequence numbers). Do not hand-roll Raft/Paxos in production — use battle-tested implementations or managed coordination.

## 5. Compiler & Language Tooling Principles

- Keep phases cleanly decoupled: **Lexer -> Parser -> AST -> Name Resolution / Type Check -> IR -> Optimization -> Codegen/VM**.
- Make diagnostics a first-class feature: accurate source spans, non-panicking error recovery (so multiple errors are reported per pass), and deterministic output.
- Test compilers with snapshot tests (e.g., `insta`) and property-based round-trip tests (parse -> pretty-print -> re-parse).
