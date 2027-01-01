# Rust Language, Traits, Errors, Macros & Async Reference

Covers Rust fundamentals, type system, Edition 2024 changes (verified against
Rust 1.85–1.101+), traits/generics, ADTs, error handling, iterators, closures,
macros, Cargo workspaces, and async Rust.

## 1. Edition & Toolchain Highlights (Verified 2027-01)

| Release / Edition | Status | Key Highlights |
| :--- | :--- | :--- |
| **Edition 2021** | Widely deployed | Disjoint struct captures in closures, `IntoIterator` for arrays, `try` prelude traits |
| **Edition 2024** *(Rust 1.85, Feb 2025)* | **Default for new crates** | Async closures (`async \|\| {}`, `AsyncFn`/`AsyncFnMut`/`AsyncFnOnce`), `use<...>` precise lifetime capture in `-> impl Trait`, reserved `gen` keyword, updated `!` never-type fallback, `unsafe_op_in_unsafe_fn` warn-by-default, `#[unsafe(no_mangle)]` / `unsafe extern "C"` |
| **Rust 1.88+ (Edition 2024)** | Stable | `let` chains (`if let Some(x) = a && let Some(y) = b`) |
| **Rust 1.100.0** *(Nov 2026)* | Stable | `Allocator` trait stabilized; Cargo lints stabilized |
| **Rust 1.101.0** *(Dec 2026)* | **Latest stable** | Current production compiler release |
| **Nightly-only** | Unstable | Polonius borrow checker (`-Zpolonius`), `gen` generator blocks, portable `std::simd`, specialization |

**Rule**: Always inspect `Cargo.toml`'s `edition` and `rust-version` (MSRV) before using Edition 2024 syntax or newer std APIs.

---

## 2. Fundamentals & Type System

- **Immutability & shadowing**: bindings are immutable by default (`let x`); use `mut` only where mutation is required. Shadowing lets you transform types cleanly (`let port = raw.parse::<u16>()?;`).
- **Make invalid states unrepresentable**: model domains with `enum` (sum types), `struct` (product types), and **newtypes** (`struct UserId(u64);`) instead of passing raw `String`/`u64` everywhere.
- **Exhaustive `match`**: avoid wildcard `_ =>` on domain enums when adding a new variant should trigger compile errors.
- **Zero-cost abstractions**: iterators, newtypes, generics (monomorphization), and `enum` dispatch compile to tight machine code with no runtime indirection unless you opt into `dyn Trait`.

## 3. Traits, Generics & Associated Types

- **Static vs dynamic dispatch**:
  - Use **generics (`T: Trait` / `impl Trait`)** for hot paths, small closed sets of types, and maximum inlining.
  - Use **trait objects (`&dyn Trait` / `Box<dyn Trait>`)** for heterogeneous collections, plugin registries, or cutting compile-time/binary-size bloat from excessive monomorphization.
- **Associated types vs generic type parameters**:
  - Use an **associated type** (`type Item;`) when a type has **one natural implementation** of the trait (e.g., `Iterator`).
  - Use a **generic parameter** (`trait From<T>`) when a type can implement the trait for **multiple** input types.
- **Blanket impls & coherence**: respect the orphan rule — implement either a local trait for a foreign type or a foreign trait for a local type (use a newtype wrapper otherwise).

## 4. `Option`, `Result` & Structured Error Handling

| Context | Recommended Pattern |
| :--- | :--- |
| **Libraries / reusable crates** | Concrete typed errors via **`thiserror`** (enum variants with `#[from]`, `#[error(...)]`, preserving error source chains) |
| **Applications / binaries / CLI** | **`anyhow::Result<T>`** or **`color-eyre`** with `.context("what was attempted")?` |
| **Recoverable absence** | `Option<T>` with combinators (`map`, `and_then`, `ok_or_else`) or `let ... else { return ...; }` |
| **Unrecoverable invariant violation** | `panic!` / `unreachable!` / `expect("invariant reason")` — **never** `unwrap()` on untrusted input or network/IO data |

## 5. Iterators, Closures & Macro Systems

- **Iterators**: prefer lazy iterator chains (`.iter().filter(...).map(...).collect()`) over manual index loops when clearer — they elide bounds checks and enable auto-vectorization. Avoid unnecessary intermediate `.collect::<Vec<_>>()` allocations.
- **Closures**: `FnOnce` (consumes captures), `FnMut` (mutates captures), `Fn` (borrows immutably). In Edition 2024, prefer **`async || {}`** (`AsyncFn*`) over `|| async move { ... }` gymnastics when borrowing from the environment.
- **Declarative macros (`macro_rules!`)**: use for small repetitive syntax/boilerplate. Keep hygiene clean (`$crate::...`).
- **Procedural macros (`#[derive(...)]`, attribute, function-like)**: live in a separate `proc-macro = true` crate using `syn` + `quote` + `proc-macro2`. Prefer plain traits/generics/const generics before reaching for proc macros (faster compiles, better IDE errors).

## 6. Async Rust, Futures & Executors

- **Futures are lazy and poll-based**: nothing runs until `.await`ed or spawned on an executor (`tokio`, `smol`, `embassy-executor`).
- **Never block the async executor**: move CPU-heavy work (> ~100µs–1ms) or synchronous filesystem/blocking C calls to `tokio::task::spawn_blocking` (or `rayon` via a channel).
- **Cancellation safety**: in `tokio::select!`, every branch future can be **dropped** at any `.await` point if another branch finishes first. Verify operations like `read_exact` / partial writes are cancellation-safe!
- **Structured concurrency & backpressure**: use bounded channels (`tokio::sync::mpsc::channel(cap)`), `JoinSet`, and `Semaphore` — avoid unbounded queues that cause OOM under traffic spikes.
- **Avoid holding `std::sync::MutexGuard` across `.await`**: either drop the guard before `.await` or use `tokio::sync::Mutex` only when a lock genuinely must span an `.await`.

## 7. Cargo Packages, Workspaces & Feature Flags

- **Workspaces**: group multi-crate apps/libs with `[workspace]` + `[workspace.dependencies]` + `[workspace.lints]` for consistent versions and Clippy/rustc rules.
- **Additive feature flags**: features **must be additive** (enabling a feature must never break or remove an API). Test both `--no-default-features` and `--all-features` in CI.
- **Compile speed hygiene**: avoid blanket `features = ["full"]` in library crates; enable only required features (`rt-multi-thread`, `macros`, `net`, `time`, etc.).
