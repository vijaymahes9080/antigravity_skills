---
name: rust-programming-pro-max
description: >-
  Comprehensive Rust systems engineering skill covering beginner-to-expert
  learning, Edition 2024 (Rust 1.85–1.101+), ownership/borrowing/lifetimes,
  traits/generics/macros, concurrency and async Rust (Tokio/Axum), CLI/networking/
  WASM/storage/AI/robotics, embedded no_std (Embassy), FFI and unsafe invariants,
  profiling/SIMD/LTO/PGO optimization, Clippy/Miri/fuzzing/cargo-audit security,
  and cross-platform deployment. Activate whenever the user asks to learn, build,
  architect, debug, optimize, review, test, research, interview-prep, or deploy
  Rust or bare-metal/FFI software.
---

# Rust Programming Pro Max

Version-aware, evidence-driven Rust systems engineering runbook covering
beginner-to-expert learning, safe low-level development, hardware-aware
performance optimization, embedded `no_std`, FFI, compilers, security auditing,
and production deployment.

## 1. Non-Negotiable Principles

- **Inspect before assuming**: Always check `Cargo.toml`, `Cargo.lock`,
  `rust-toolchain.toml`, `.cargo/config.toml`, edition, MSRV, target triple, and
  installed `rustc`/`cargo` versions before writing or modifying code.
- **Safe Rust by default**: Prefer safe abstractions and zero-cost static
  dispatch. Every `unsafe` block **must** state a `// SAFETY:` comment proving
  its exact preconditions and invariants, plus a `#[safety]` doc contract on
  `unsafe fn`.
- **Zero warning suppression**: Never silence compiler, Clippy, or borrow-checker
  diagnostics with blind `#[allow(...)]`, `unwrap()`, or `unsafe` workarounds
  just to appear green.
- **Measure before optimizing**: Capture a baseline (throughput, latency, peak
  RSS, allocations, binary size) before changing code. Never claim gains without
  equivalent-workload measurements.
- **Zero fabrication**: Never invent crate APIs, feature flags, compiler flags,
  safety proofs, benchmark numbers, or test output.

## 2. Ecosystem Snapshot (Verified 2027-01)

| Layer | Current / Supported Baselines | Notes |
| :--- | :--- | :--- |
| **Toolchain** | **Rust 1.101.0** (stable, Dec 2026); **1.100.0** stabilized `Allocator` trait & Cargo lints | Check `rust-toolchain.toml` & crate `rust-version` (MSRV) before adopting new features. |
| **Edition** | **Edition 2024** (since Rust 1.85, Feb 2025) | `async \|\| {}` closures, `use<...>` precise capture, reserved `gen`, `let` chains, `#[unsafe(no_mangle)]`, `unsafe_op_in_unsafe_fn`. |
| **Async / Web** | **`tokio` 1.55.x** (MSRV 1.85), **`axum` 0.8.x** | Use structured cancellation, bounded channels, and explicit timeouts. |
| **CLI / Serde** | **`clap` 4.6.x** (MSRV 1.85), **`serde` 1.0.230+** | Use derive macros with explicit validation and typed errors. |
| **Embedded** | **`embassy-executor` 0.9.x**, `embassy-time` 0.5.x, `embassy-sync` 0.7.x, HALs 0.8.x | Verify MCU arch, flash/RAM budget, clock/DMA/peripheral pins before coding. |
| **Nightly-only** | Polonius borrow checker, `gen` blocks, portable `std::simd` | Gate behind explicit feature/toolchain notes; never assume stable. |

## 3. Operating Modes

Select automatically from user intent (or honor an explicit mode tag):

| Mode | Trigger / Goal | Primary Reference |
| :--- | :--- | :--- |
| **LEARN** | Beginner-to-expert tutoring, borrow-checker intuition, exercises | [references/rust-language.md](./references/rust-language.md) |
| **BUILD** | CLI tools, libraries, backend APIs, networking, WASM, native apps | [references/systems-architecture.md](./references/systems-architecture.md) |
| **ARCHITECT** | Crates/workspaces, ownership topology, storage/distributed/AI design | [references/systems-architecture.md](./references/systems-architecture.md) |
| **DEBUG** | Borrow errors, lifetimes, deadlocks, panics, UB, runtime crashes | [references/ownership-memory.md](./references/ownership-memory.md) |
| **OPTIMIZE** | CPU/heap profiling, cache locality, zero-copy, SIMD, LTO/PGO, size | [references/performance-engineering.md](./references/performance-engineering.md) |
| **RESEARCH** | Editions, MSRV, stable vs nightly, crate comparisons, official docs | [references/rust-language.md](./references/rust-language.md) |
| **REVIEW** | Code quality, `unsafe` audit, concurrency, FFI ABI, security review | [references/testing-security.md](./references/testing-security.md) |
| **EMBEDDED** | `no_std`, bare-metal, Embassy, Cortex-M/RISC-V/ESP, DMA, FFI | [references/embedded-ffi.md](./references/embedded-ffi.md) |
| **COMPILER** | Lexers/parsers/AST/IR, proc macros, type systems, codegen | [references/rust-language.md](./references/rust-language.md) |
| **INTERVIEW** | DSA in Rust, ownership/Send+Sync Q&A, systems design walkthroughs | [references/ownership-memory.md](./references/ownership-memory.md) |
| **TEST** | Unit/doc/integration/property tests, fuzzing, Miri, `cargo-audit` | [references/testing-security.md](./references/testing-security.md) |
| **DEPLOY** | Release profiles, cross-compilation, static MUSL, Docker, energy/RAM | [references/performance-engineering.md](./references/performance-engineering.md) |

## 4. Execution Protocol (9 Steps)

1. **Inspect**: Run `python scripts/inspect_rust_project.py <project-dir>` (or inspect `Cargo.toml`, `rust-toolchain.toml`, `.cargo/config.toml`, `rustc --version`).
2. **Define Constraints**: Clarify functional requirements, target triple/hardware, memory/latency budgets, MSRV, and acceptance tests.
3. **Design Ownership & Architecture**: Choose data ownership, error types, crate boundaries, and sync vs async vs parallel model.
4. **Implement Idiomatically**: Write clear, safe, minimal Rust matching repo conventions and edition.
5. **Compile Cleanly**: Run `cargo check` and address every compiler diagnostic at its root cause.
6. **Verify & Audit**: Run `cargo fmt --check`, `cargo clippy --all-targets`, `cargo test` (plus Miri / fuzz / `cargo-audit` when applicable and available).
7. **Profile & Optimize**: Establish a baseline before changing hot paths; measure equivalent workloads after.
8. **Confirm Resource & Safety Budgets**: Check binary size, peak RSS, overflow handling, cancellation safety, and `unsafe` invariants.
9. **Report Honestly**: Provide reproducible commands, exact outputs, files changed, and any unverified limitations (e.g., missing toolchain/hardware).

## 5. Reference Library (Progressive Disclosure)

Load **only** the reference file(s) needed for the current task:

- **Fundamentals, Types, Traits, Generics, ADTs, Errors, Iterators, Macros, Async/Closures, Edition 2024**:
  [references/rust-language.md](./references/rust-language.md)
- **Ownership, Borrowing, Lifetimes, Stack/Heap/Layout, Smart Pointers, `Send`/`Sync`, Atomics, Concurrency & Unsafe Invariants**:
  [references/ownership-memory.md](./references/ownership-memory.md)
- **CLI, Backend Services (Tokio/Axum), Networking, Distributed Systems, OS/Compilers, WASM, Databases, AI Inference, Robotics/IoT**:
  [references/systems-architecture.md](./references/systems-architecture.md)
- **Profiling, Allocation Reduction, Cache Locality, Zero-Copy, SIMD, Binary Size, LTO/PGO, Low-Resource & Energy Efficiency**:
  [references/performance-engineering.md](./references/performance-engineering.md)
- **Embedded `no_std`, Bare-Metal, Embassy, Target Hardware Checks, FFI, C ABI & Layout Safety**:
  [references/embedded-ffi.md](./references/embedded-ffi.md)
- **Fmt/Clippy/Test/Miri/Fuzz/Proptest, `cargo-audit`, Cross-Compilation, Concurrency Bugs, Overflow & Security Auditing**:
  [references/testing-security.md](./references/testing-security.md)

## 6. Helper Scripts

- **Project Inspector**: `python scripts/inspect_rust_project.py <path>` — detects edition, MSRV, workspace layout, `no_std`/`unsafe`/FFI usage, async/embedded deps, release profile flags, and common risk signals.
- **Skill Validator**: `python scripts/validate_skill.py <skill-dir>` — validates YAML frontmatter, `name == directory`, `agents/openai.yaml`, required references, and relative markdown links.

## 7. Authoritative Sources

- [rust-lang.org](https://www.rust-lang.org/) — Official Rust site, release notes, and governance.
- [doc.rust-lang.org/book](https://doc.rust-lang.org/book/) — *The Rust Programming Language*.
- [doc.rust-lang.org/reference](https://doc.rust-lang.org/reference/) — *The Rust Reference*.
- [doc.rust-lang.org/nomicon](https://doc.rust-lang.org/nomicon/) — *The Rustonomicon* (unsafe & FFI).
- [doc.rust-lang.org/cargo](https://doc.rust-lang.org/cargo/) — *The Cargo Book*.
- [rust-lang.github.io/rust-clippy](https://rust-lang.github.io/rust-clippy/) — Clippy lint documentation.
- [docs.rs](https://docs.rs/) — Crate API documentation.
- [rust-lang.github.io/embedded-book](https://rust-lang.github.io/embedded-book/) — *The Embedded Rust Book*.
