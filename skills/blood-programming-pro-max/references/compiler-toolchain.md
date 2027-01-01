# Compiler, Toolchain, Windows 11 & LLVM Reference

## 1. Documented CLI Commands

Always check `blood --help` and `blood <subcommand> --help` before passing flags:

| Command | Purpose |
| :--- | :--- |
| `blood --version` | Verify exact installed compiler version |
| `blood guide` / `blood guide language` / `blood guide std` | Offline version-matched documentation |
| `blood map --sig '<pattern>'` | Query exact type signatures (e.g., `std.text.*`) |
| `blood new <name>` | Scaffold a new project workspace |
| `blood check` | Fast incremental type, ownership, and service checks |
| `blood test` | Built-in property-based testing with shrinking & change skipping |
| `blood build` | Compile native or WebAssembly artifact |
| `blood run` | Build and execute project |
| `blood update` | Update toolchain (do **not** run without user authorization!) |

## 2. Windows 11 Verification Checklist (Experimental Support)

Native Windows support in Blood is documented as **experimental** (64-bit Windows 10/11 x86-64):

1. Check installed `blood --version` (do **not** assume PATH is set; default Windows installer path is `%LOCALAPPDATA%\Programs\Blood\bin`).
2. Verify LLVM prerequisites: Clang 16+ and `lld-link.exe` (e.g., `winget install LLVM.LLVM` or `scoop install llvm`).
3. Verify Visual Studio Build Tools (Desktop development with C++ workload + Windows 10/11 SDK).
4. Verify PowerShell (`pwsh` 7 or Windows PowerShell 5.1) and Git LF line endings (`core.autocrlf=false`, `core.eol=lf`, `core.symlinks=false`).
5. Consult `docs/windows-bootstrap.md` in `anomalyco/blood` for exact release-matched steps.
6. Test a **minimal `blood new` -> `blood check` -> `blood test` -> `blood run`** project before attempting complex apps.
7. Consider **WSL** only when native Windows builds hit an upstream bug or unsupported dependency (note: do **not** install WSL or toolchains without user authorization).

## 3. Dual Compilation Targets

- **Native Machine Code**: lowered via LLVM / Clang toolchain to native binaries.
- **WebAssembly**: targets documented include `wasm32-wasip1` and `wasm32-unknown-unknown` (verify exact flag syntax via `blood build --help`).
- **Staged builds & constant digests**: nominal type layouts are tied to baked constant digests for incremental consistency.

## 4. Compiler Pipeline Areas for Research

1. Lexical analysis & parsing
2. Abstract Syntax Trees (AST) & spans
3. Type checking & inference
4. Ownership / view / borrow checking (no `'a` lifetimes)
5. Typed effect / service checking (`needs` / `provides`)
6. Intermediate Representations (IR)
7. LLVM lowering, optimization passes & native code generation
8. Self-hosting compiler architecture & bootstrapping
9. Cross-compilation, diagnostics, incremental caching & LSP tooling
10. Reproducible builds & compiler correctness testing

Always tag each compiler claim as **implemented**, **documented**, **experimental**, or **research proposal**.
