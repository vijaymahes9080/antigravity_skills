# Performance Engineering & Resource Optimization Reference

Covers profiling (CPU & heap), allocation reduction, cache locality, zero-copy
processing, SIMD, binary size & startup tuning, release profiles (LTO/PGO),
parallel vs async selection, low-resource/offline deployment, and energy efficiency.

## 1. Golden Rule: Baseline First, Measure Always

Never optimize blind or report unmeasured speedups.

1. Record the **exact command, hardware, compiler version, and input workload**.
2. Capture **baseline metrics**: throughput (ops/s or req/s), latency (p50/p95/p99), peak RSS, allocation count/bytes, and binary size.
3. Profile to isolate the top bottleneck.
4. Change **one variable at a time**, verify correctness (`cargo test`), and re-measure on the **exact same workload**.

---

## 2. Profiling & Benchmarking Tools

| Need | Tooling |
| :--- | :--- |
| **Microbenchmarks** | **`criterion`** or **`divan`** (`std::hint::black_box` to stop dead-code elimination) |
| **CPU flamegraphs** | **`cargo-flamegraph`** (Linux `perf` / macOS DTrace / Windows), `samply`, `perf record` + `perf report` |
| **Heap / allocations** | **`dhat-rs`** (global alloc profiler), `heaptrack`, `jemalloc` stats, `valgrind --tool=massif` |
| **Cache misses / branches** | `perf stat -e cycles,instructions,cache-misses,branch-misses` |
| **Binary bloat** | **`cargo-bloat`** (`--release --crates`), **`cargo-llvm-lines`** (generic instantiation bloat) |
| **Assembly inspection** | **`cargo-show-asm`** (`cargo asm --release <fn>`) |

---

## 3. Allocation Reduction, Cache Locality & Zero-Copy

- **Data-Oriented Design (SoA vs AoS)**: for tight numerical or filtering loops over large arrays, Struct-of-Arrays (separate `Vec<f32>` fields) improves cache-line utilization and enables SIMD auto-vectorization.
- **Avoid pointer chasing**: prefer flat `Vec<T>` / arenas over `Vec<Box<T>>`, `HashMap` with tiny structs, or `LinkedList`.
- **Faster hashing for non-adversarial internal maps**: Rust's default `SipHash` defends against HashDoS. For **internal, trusted keys** (never untrusted user keys!), `rustc-hash` (`FxHashMap`) or `ahash` can dramatically reduce hashing CPU.
- **Zero-copy parsing**: borrow `&str` / `&[u8]` directly from the input buffer, use `Cow<'a, str>` when escaping is rare, and `bytes::Bytes` / `zerocopy` / `rkyv` where alignment and lifetime invariants permit.
- **Buffer reuse**: hoist `Vec`/`String` allocations outside loops and call `.clear()` (preserves capacity). Use `SmallVec` / `ArrayVec` only when profiling shows short-stack buffers eliminate real heap churn.

## 4. SIMD & Hardware Acceleration

- **First, help auto-vectorization**: iterate cleanly over slices (`.chunks_exact(N)`), avoid loop-carried dependencies, and avoid indexing bounds checks inside inner loops. Inspect with `cargo-show-asm`.
- **Target CPU tuning**: evaluate `RUSTFLAGS="-C target-cpu=native"` **only** when deploying to known identical CPUs (never for portable public binaries!).
- **Explicit SIMD (stable)**: use architecture-gated intrinsics (`std::arch::x86_64` / `aarch64`) wrapped with runtime feature detection (`is_x86_feature_detected!("avx2")`) and a safe scalar fallback, or crates like `wide` / `pulp`.
- **Portable SIMD (`std::simd`)**: currently **nightly-only** — gate behind explicit flags and document instability.

## 5. Release Profile, LTO, PGO & Binary Size

### Balanced Speed-First Release Profile

```toml
[profile.release]
opt-level = 3
lto = "thin"          # Faster build than "fat", strong cross-crate inlining
codegen-units = 1     # Better optimization; slower release compile
strip = "symbols"     # Smaller binary; keep debuginfo in CI artifacts if profiling prod!
```

### Size-First Release Profile (Embedded / Edge / Tiny Containers)

```toml
[profile.release]
opt-level = "z"       # Or "s" — ALWAYS benchmark both (sometimes "s" is smaller & faster)
lto = true
codegen-units = 1
panic = "abort"       # Removes unwinding tables (verify FFI/catch_unwind compatibility!)
strip = true
```

- **PGO (Profile-Guided Optimization)**: compile instrumented binary (`-Cprofile-generate`), run representative workload, merge with `llvm-profdata`, rebuild with `-Cprofile-use`. Always measure against baseline `lto="thin"`.
- **Startup time**: minimize static constructors, lazy-load heavy tables (`OnceLock`), avoid parsing huge config files synchronously at boot.

## 6. Parallel vs Async Execution

- **IO-bound concurrency (100s–100,000s sockets/timers)** -> **async** (`tokio` / `embassy`).
- **CPU-bound data parallelism (image/crypto/parsing/math)** -> **parallel** (`rayon`), bounded to physical/logical cores.
- **Hybrid**: use `tokio::task::spawn_blocking` or send work over a bounded channel to a dedicated `rayon` pool so CPU bursts never starve network poll loops.

## 7. Low-Resource, Offline & Energy-Efficient Deployment

- **Static Linux binaries**: target `x86_64-unknown-linux-musl` or `aarch64-unknown-linux-musl` for zero-dependency `FROM scratch` / distroless containers (watch allocator behavior: `musl`'s default malloc can be slower under heavy multi-threaded allocs — benchmark `mimalloc`/`jemalloc` if alloc-bound!).
- **Energy efficiency**: reduce busy-polling/spin-loops (`sleep`/event wakeup instead of spinning), batch wakeups on embedded MCUs (sleep states `WFI`/`WFE`), cut redundant JSON serialization and allocations (fewer CPU cycles directly equals lower joules).
