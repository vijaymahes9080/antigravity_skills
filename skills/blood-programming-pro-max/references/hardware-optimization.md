# Hardware-Aware Optimization & Fair Comparison Reference

## 1. Measurement-First Protocol

Never claim Blood is faster, smaller, or more efficient than Rust, Java, or C
without reproducible, equivalent-workload measurements.

1. Record **exact environment**: CPU model, core count, RAM, OS, kernel, power profile.
2. Record **exact toolchains & flags**: `blood --version`, `rustc --version`, `java -version`, optimization flags, target triple.
3. Verify **identical correctness** across implementations (same inputs, outputs, error handling, overflow semantics).
4. Measure **multiple runs** (report median, min/max, or p50/p95/p99), accounting for JVM warmup separately from cold startup!
5. Track relevant metrics: wall time, throughput, peak RSS, binary/artifact size, startup time, and allocation behavior.

## 2. Blood Optimization Checklist (Verify Per Version)

- **Allocation & copying**: prefer borrowing/views over unnecessary ownership copies or clones where semantics permit.
- **Stack vs heap**: inspect allocation behavior empirically; avoid unnecessary heap allocations in hot loops.
- **Memory layout & cache locality**: group hot fields together, use contiguous collections, avoid pointer chasing.
- **LLVM native optimizations**: check `blood build --help` for optimization level flags and target CPU flags before using them.
- **SIMD & hardware compatibility**: verify whether the current Blood release exposes SIMD intrinsics or relies purely on LLVM auto-vectorization; do not fabricate intrinsics.
- **Parallelism**: measure single-threaded baseline first before introducing concurrent execution.
- **Binary size & startup**: measure release builds directly; check stripping/linking options supported by the installed compiler.

## 3. Controlled Comparison Template (Blood vs Rust vs Java)

```markdown
| Metric | Blood (<ver>) | Rust (<ver>) | Java (<ver>) | Notes |
| :--- | :--- | :--- | :--- | :--- |
| Correctness check | pass/fail | pass/fail | pass/fail | Identical test suite |
| Cold startup (ms) | measured | measured | measured | Same input |
| Warm throughput (ops/s) | measured | measured | measured | Steady state |
| Peak RSS (MB) | measured | measured | measured | Same dataset |
| Binary / artifact size | measured | measured | measured | Strip/JRE noted |
```

If any compiler is **not installed** or a benchmark was **not executed**, mark
the cell `not measured` — never estimate or invent numbers.
