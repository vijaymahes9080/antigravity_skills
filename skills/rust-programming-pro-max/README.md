# Rust Programming Pro Max

An independent, reusable, version-aware AI programming skill for **Rust 2024 Edition (1.85–1.101+)**, ownership & memory layout, traits/macros, async (`tokio` 1.55 / `axum` 0.8), embedded `no_std` (`embassy-rs`), FFI/unsafe invariants, performance engineering (profiling, SIMD, LTO/PGO), and verification/security (`clippy`, `miri`, fuzzing, `cargo-audit`).

## Structure

```text
rust-programming-pro-max/
├── SKILL.md                              # Core rules, modes, 9-step protocol
├── agents/
│   └── openai.yaml                       # Agent metadata & invocation policy
├── references/
│   ├── rust-language.md                  # Edition 2024, types, traits, ADTs, errors, macros, async
│   ├── ownership-memory.md               # Ownership, lifetimes, layout, Send/Sync, atomics, unsafe
│   ├── systems-architecture.md           # CLI, Tokio/Axum, networking, OS/compiler, WASM, DB, AI, robotics
│   ├── performance-engineering.md        # Profiling, cache locality, zero-copy, SIMD, LTO/PGO, binary size
│   ├── embedded-ffi.md                   # no_std, Embassy, Cortex-M/RISC-V/ESP, FFI & C ABI
│   └── testing-security.md               # fmt/clippy/test, proptest, fuzz, Miri, cargo-audit, cross-compile
└── scripts/
    ├── inspect_rust_project.py           # Zero-dependency Cargo/Rust risk inspector
    └── validate_skill.py                 # Skill structure, frontmatter & link validator
```

## Operating Modes

`LEARN` · `BUILD` · `ARCHITECT` · `DEBUG` · `OPTIMIZE` · `RESEARCH` · `REVIEW` · `EMBEDDED` · `COMPILER` · `INTERVIEW` · `TEST` · `DEPLOY`

## Validation

```bash
python scripts/validate_skill.py .
python scripts/inspect_rust_project.py /path/to/rust-project
```

## Installation

Copy the `rust-programming-pro-max` directory into your agent's skills directory:
- **Antigravity (global)**: `~/.gemini/config/skills/rust-programming-pro-max`
- **Antigravity (project-scoped)**: `.agents/skills/rust-programming-pro-max`

## Primary Sources

- https://www.rust-lang.org/
- https://doc.rust-lang.org/book/
- https://doc.rust-lang.org/reference/
- https://doc.rust-lang.org/nomicon/
- https://doc.rust-lang.org/cargo/
- https://rust-lang.github.io/rust-clippy/
- https://docs.rs/
- https://rust-lang.github.io/embedded-book/
