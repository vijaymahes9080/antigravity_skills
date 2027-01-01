# Verification, Testing, Fuzzing & Security Auditing Reference

Covers standard Cargo verification gates, property-based testing, fuzzing,
Miri, `cargo-audit`/`cargo-deny`, cross-compilation, concurrency/overflow
defenses, and FFI/security auditing.

## 1. Standard Verification Pipeline (Run Applicable Tools)

```bash
cargo fmt --check
cargo check --all-targets
cargo clippy --all-targets --all-features -- -D warnings   # Or project workspace lints
cargo test --all-targets
cargo test --doc
cargo build --release
```

- **Never** suppress warnings blindly with `#[allow(clippy::all)]` or `#![allow(warnings)]`. Fix the root cause or apply a tightly scoped `#[expect(clippy::..., reason = "...")]` with justification.
- For libraries with feature flags, also verify `--no-default-features` and minimal feature combinations.

---

## 2. Advanced Verification Tools

| Tool | Purpose | Example Command |
| :--- | :--- | :--- |
| **`proptest` / `quickcheck`** | Property-based testing (round-trips, invariants, edge cases) | `cargo test` (runs inside standard test suite) |
| **`cargo-fuzz` (libFuzzer)** | Coverage-guided fuzzing for parsers, codecs, `unsafe` code | `cargo +nightly fuzz run parse_target` |
| **`Miri`** | Interpreter detecting UB (dangling ptrs, uninit reads, aliasing violations, data races) in supported `unsafe` Rust | `cargo +nightly miri test` |
| **`loom`** | Exhaustive concurrency interleaving model checker for atomics/locks | `RUSTFLAGS="--cfg loom" cargo test --release` |
| **`cargo-audit`** | Scans `Cargo.lock` against RustSec Advisory Database (CVEs) | `cargo audit` |
| **`cargo-deny`** | Policy checks for advisories, licenses, bans, duplicate crates, sources | `cargo deny check` |
| **`cargo-semver-checks`** | Detects accidental breaking semver API changes in library crates | `cargo semver-checks` |

---

## 3. Cross-Compilation & Target-Specific Builds

- Install target stdlib: `rustup target add <triple>` (e.g., `x86_64-unknown-linux-musl`, `aarch64-unknown-linux-gnu`, `wasm32-unknown-unknown`, `thumbv7em-none-eabihf`).
- For complex C/sys-crate cross builds, prefer **`cross`** (Docker-based) or **`cargo-zigbuild`** (`cargo zigbuild --target aarch64-unknown-linux-gnu --release`).
- Verify `cfg(target_os = ...)`, `cfg(target_arch = ...)`, and `cfg(target_pointer_width = ...)` branches compile on every promised tier.

---

## 4. Security & Reliability Audit Checklist

### Memory & Arithmetic Safety
- **Integer overflow**: Rust panics on overflow in **debug** builds and **wraps silently in release** builds! For untrusted sizes, billing, or offsets, explicitly use `checked_add`/`checked_mul`, `saturating_*`, or `overflowing_*`.
- **Untrusted allocation / DoS**: never `Vec::with_capacity(untrusted_len)` without capping `untrusted_len` first (zip bombs / crafted length headers cause immediate OOM aborts).
- **Indexing panics**: avoid `slice[i]` on untrusted indices; use `.get(i)` and handle `None`.
- **`unsafe` audit**: every `unsafe` block must have a verifiable `// SAFETY:` proof; reject unnecessary `unsafe`, raw `static mut`, and unvalidated `transmute`.

### Concurrency & Async Hazards
- **Deadlocks**: inspect nested lock acquisitions for lock-ordering cycles; never hold `std::sync::Mutex` across `.await`.
- **Cancellation safety**: audit `tokio::select!` arms for dropped futures losing partial reads/writes.
- **Unbounded queues / tasks**: cap `mpsc` channels, `Semaphore` permits, and spawned background tasks.

### Input Validation, Crypto & Secrets
- **Path traversal**: canonicalize/validate relative paths do not escape base directory (watch symlinks!).
- **Command injection**: use `std::process::Command::new(bin).arg(...)` — never shell-interpolate user input into `sh -c` / `cmd /C`.
- **SQL injection**: use parameterized queries (`sqlx::query!`) — never `format!("SELECT ... {user_input}")`.
- **Crypto**: use vetted crates (`rustls`, `ring`, `aws-lc-rs`, `argon2`, `ed25519-dalek`, `chacha20poly1305`) and constant-time comparisons (`subtle::ConstantTimeEq`). Use `zeroize` to wipe secret key buffers when dropped.
- **Panic-free production boundaries**: verify untrusted network payloads cannot trigger `unwrap()`, `expect()`, or slice-panic crashes.
