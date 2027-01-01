---
name: blood-programming-pro-max
description: >-
  Evidence-first AI engineering skill for Anomaly's Blood programming language
  (pre-alpha, blood-lang.org, github.com/anomalyco/blood). Covers version-matched
  discovery via local `blood guide` and `blood map --sig`, ownership without
  lifetimes, typed effects/services (`needs`/`provides`), refinement & `verify`
  model checking, LLVM native & WebAssembly compilation, Windows 11/WSL
  toolchain checks, compiler research, hardware-aware optimization, and
  experimental safety guardrails. Activate whenever the user asks to learn,
  build, debug, research, benchmark, compare, review, test, or migrate Blood
  code or compilers.
---

# Blood Programming Pro Max

Primary-source, version-locked engineering runbook for the **Blood** systems
programming language developed by **Anomaly** (`anomalyco/blood`). Because
Blood is an **evolving pre-alpha language**, **never guess syntax or stdlib
APIs from Rust, Java, C, or memory** — always verify against the installed
compiler version, its built-in guides, and passing official examples.

## 1. Non-Negotiable Ground-Truth Rules

1. **Discover before writing**: Run `blood --version`, `blood guide`, and
   `blood map --sig '<module>.*'` before authoring Blood code. If `blood` is
   not installed, explicitly state that you cannot verify syntax against a
   local compiler and rely strictly on primary-source links.
2. **Never extrapolate from Rust/Java/C**: Blood has ownership *without*
   lifetime annotations (`'a`), typed effects/services (`needs`/`provides`), and
   its own CLI/stdlib/error model.
3. **Separate status honestly**: Always label each statement as one of:
   - **Implemented & verified** (confirmed by local compiler/tests)
   - **Documented** (present in `docs/` or official `blood guide`)
   - **Experimental** (e.g., Windows native builds, evolving checker rules)
   - **Research proposal** (unimplemented design idea)
4. **Pre-alpha safety boundary**: Never recommend unaudited Blood crypto/TLS
   for production. Use synthetic data for security-sensitive experiments.
   Distinguish *"it compiles"* from *"it is formally memory-safe"*.
5. **Do not install or mutate toolchains without authorization**: Preserve
   existing compiler pins. Never fabricate packages, benchmarks, or test passes.

## 2. Official Primary Sources

- [github.com/anomalyco/blood](https://github.com/anomalyco/blood) — Compiler & stdlib source
- [blood-lang.org](https://blood-lang.org/) — Official site & installer
- [Releases](https://github.com/anomalyco/blood/releases) — Versioned changelogs & binaries
- [docs/](https://github.com/anomalyco/blood/tree/dev/docs) — Guides & `windows-bootstrap.md`
- [examples/](https://github.com/anomalyco/blood/tree/dev/examples) — Passing official examples
- [skills/blood](https://github.com/anomalyco/blood/tree/dev/skills/blood) — Official compiler-bundled skill (`SKILL.md`)

## 3. Operating Modes

| Mode | Trigger / Goal | Primary Reference |
| :--- | :--- | :--- |
| **LEARN** | Beginner-to-expert Blood concepts verified via local guides | [references/language-reference.md](./references/language-reference.md) |
| **BUILD** | Supported CLI, native, file-processing, HTTP (synthetic), WASM apps | [references/systems-development.md](./references/systems-development.md) |
| **RESEARCH** | Language design, pre-alpha features, official docs & RFC-level study | [references/research-workflows.md](./references/research-workflows.md) |
| **COMPILER** | Lexer/parser/AST/type/effect/ownership checking, IR, LLVM lowering | [references/compiler-toolchain.md](./references/compiler-toolchain.md) |
| **DEBUG** | Compiler errors, `view_escapes`, ownership/effect diagnostics, runtime | [references/ownership-effects.md](./references/ownership-effects.md) |
| **OPTIMIZE** | Stack/heap, copying, layout/cache, LLVM opts, SIMD, binary size | [references/hardware-optimization.md](./references/hardware-optimization.md) |
| **COMPARE** | Controlled, fair Blood vs Rust vs Java benchmarks (no hype) | [references/hardware-optimization.md](./references/hardware-optimization.md) |
| **REVIEW** | Ownership gaps, dependencies, pre-alpha production-readiness audit | [references/testing-compatibility.md](./references/testing-compatibility.md) |
| **TEST** | `blood check`, `blood test` (property/shrinking), `verify` models | [references/testing-compatibility.md](./references/testing-compatibility.md) |
| **MIGRATE** | Compiler upgrades, version-pin updates, breaking-change audits | [references/testing-compatibility.md](./references/testing-compatibility.md) |

## 4. Intelligent Execution Workflow (10 Steps)

1. **Scope & Criteria**: Clarify the task, target platform (Linux/macOS/Windows/WASM), and verifiable acceptance criteria.
2. **Detect Compiler & Platform**: Run `python scripts/inspect_blood_project.py <project-dir>` (or `blood --version` + check LLVM/Clang/linker).
3. **Read Version-Matched Guides**: Run `blood guide`, `blood guide language`, `blood guide std`, and `blood map --sig '<prefix>.*'` as needed.
4. **Inspect Dependencies & Capabilities**: Verify package maturity and whether the required feature actually exists in the installed release.
5. **Design Minimal Solution**: Keep scope tight; plan an explicit fallback (Rust/Java/Go/C) if Blood lacks a required production capability.
6. **Implement Version-Compatible Code**: Follow exact idioms from the installed `skills/blood/SKILL.md` and `examples/`.
7. **Check & Test**: Run `blood check` and `blood test` (plus `blood build` / `blood run` when applicable).
8. **Diagnose from Real Output**: Fix errors strictly using actual compiler diagnostics — never blind guesswork.
9. **Benchmark (When Requested)**: Record hardware, compiler version, flags, and equivalent-workload before/after measurements.
10. **Report Honestly**: Separate verified results, untested code paths, documented limitations, and research proposals.

## 5. Reference Library (Progressive Disclosure)

Load **only** what the current task needs:

- **Syntax, Primitives, Control Flow, Structs/Enums/Generics/Traits, Pattern Matching, Stdlib Discovery**:
  [references/language-reference.md](./references/language-reference.md)
- **Ownership Without Lifetimes, Views/Borrows, Typed Effects & Services (`needs`/`provides`), Errors (`fails`), Concurrency & Refinements**:
  [references/ownership-effects.md](./references/ownership-effects.md)
- **CLI Commands, Windows 11/LLVM Prerequisites, Compiler Pipeline, Self-Hosting, Cross-Compile & WASM**:
  [references/compiler-toolchain.md](./references/compiler-toolchain.md)
- **Supported App Types (CLI, File IO, Synthetic HTTP, WASM, Prototypes) & Dependency Evaluation**:
  [references/systems-development.md](./references/systems-development.md)
- **Stack/Heap, Layout/Cache, LLVM Opts, SIMD, Binary Size, Startup, Controlled Blood vs Rust vs Java Comparisons**:
  [references/hardware-optimization.md](./references/hardware-optimization.md)
- **Property Testing, `verify` Model Checking, Version Pinning, Experimental Safety, Migrations & Pre-Alpha Readiness**:
  [references/testing-compatibility.md](./references/testing-compatibility.md)
- **Compiler & PL Research Workflows, Claim Classification & Upstream Discovery Protocol**:
  [references/research-workflows.md](./references/research-workflows.md)

## 6. Helper Scripts

- **Project & Toolchain Inspector**: `python scripts/inspect_blood_project.py <path>` — checks local `blood`, `clang`, `llc`, `wsl`, project files, and pre-alpha risk signals (unverified crypto/TLS, missing pins, etc.).
- **Skill Validator**: `python scripts/validate_skill.py <skill-dir>` — validates frontmatter, `name == directory`, `agents/openai.yaml`, required files, and relative links.
