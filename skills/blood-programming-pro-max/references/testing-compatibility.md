# Testing, Compatibility, Migrations & Experimental Safety Reference

## 1. Reproducible Verification Workflow

```bash
blood --version
blood check
blood test
blood build
blood run
```

- `blood test` provides built-in **property-based testing** with automatic
  shrinking of failing inputs and incremental skipping of unchanged tests.
- Leverage **service swapping** (`needs`/`provides`) so tests inject fake clocks,
  filesystems, or network stubs deterministically.
- Explore the **`verify`** library for finite-state model checking when
  verifying protocol invariants or state machines.

## 2. Pre-Alpha Safety & Production Readiness Gate

Evaluate every Blood component independently against these questions:

1. **Compiler version pinned?** Always record the exact release tag/commit used.
2. **Ownership-checker gaps reviewed?** Check release notes and open issues for
   your exact compiler version — compilation success is **not** a complete
   memory-safety proof.
3. **No unaudited crypto / TLS in production?** Do not handle real secrets, PII,
   auth tokens, or live payment traffic with unaudited pre-alpha libraries.
4. **Synthetic data only?** Use fake/synthetic fixtures for networking, HTTP,
   and security experiments.
5. **Fallback documented?** Keep a clear migration/escape path (e.g., Rust or
   Java) for production-critical subsystems.

## 3. Version Upgrades & Migrations (`MIGRATE` Mode)

Treat every Blood compiler upgrade as a **breaking-change candidate**:
1. Snapshot current `blood --version` and passing `blood test` baseline.
2. Read the release changelog on `https://github.com/anomalyco/blood/releases`.
3. Do **not** run `blood update` without explicit user authorization.
4. Upgrade in an isolated branch/environment, re-run `blood guide` to diff
   changed syntax/stdlib APIs, then run `blood check` -> `blood test` -> `blood build`.
5. Document every syntax/API/behavior delta and any unresolved regressions.
