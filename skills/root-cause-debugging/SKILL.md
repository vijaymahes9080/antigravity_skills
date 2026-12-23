---
name: root-cause-debugging
description: Systematic hypothesis-driven root-cause debugging, AST-level trace analysis, minimal surgical patching, zero-collateral-edits enforcement, and regression test verification.
---

# Master Root-Cause Debugging & Surgical Bugfix Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Software Engineering, Reliability & Maintenance
- **Target Roles**: Senior Software Engineer, Site Reliability Engineer (SRE), Bugfix Specialist, QA Automation Engineer
- **Architectural Layer**: Layer 1 (Core Engineering Standards & Defensive Patching)
- **Supported Invocations**: `/root-cause-debugging`, `/task-surgical-bugfix`, `/debug`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "debug error", "fix stack trace", "investigate exception", "find root cause", "troubleshoot crash", "surgical bugfix", "fix this bug without touching anything else", "minimal diff bugfix", "isolated patch".
- **Contextual Inferences**: Failed unit test outputs, unhandled runtime crashes, production error logs, regression investigations, flaky CI failures.
- **Chained Predecessors**: `repo-audit` or direct issue report.
- **Explicit Exclusions**:
  - Do NOT use when designing greenfield features without existing code or bugs.
  - Do NOT use when the user explicitly requests broad refactoring or architectural redesign alongside the bugfix.

## 3. Real-Time Execution & Research Workflow

### Step 1: Baseline Lockdown & Minimal Reproduction
- Run the failing test or reproduce the crash in isolation before reading or editing unrelated code:
  ```bash
  # Python / Node / Go / Rust focused test execution
  pytest tests/test_offending.py -k "test_name" -v
  npm test -- -t "offending test case"
  go test -v -run TestOffending ./pkg/...
  cargo test offending_test -- --nocapture
  ```
- If no test exists, write a minimal failing reproducer test first so the failure is deterministic.

### Step 2: Causal Mechanism, Git History & Live CVE/Doc Lookup
- Trace the exact call stack, state transitions, async event ordering, and boundary conditions.
- Inspect recent commits, PR context, and blame on the offending lines to understand original intent:
  ```bash
  git log -S "offendingFunction" -p -n 3
  git blame -L 120,145 path/to/file
  gh pr list --search "offendingFunction" --state merged --limit 5
  ```
- When an error originates in a third-party library, framework upgrade, or runtime quirk, use `search_web` to check live release notes, GitHub issues, or CVEs for the exact package version before guessing workarounds.

### Step 3: Falsifiable Hypothesis Formulation
- State the root cause as a falsifiable hypothesis before editing:
  > *"The failure occurs because condition X causes variable Y to be uninitialized/out-of-bounds during event Z."*
- Verify the hypothesis against the actual code paths or with a targeted log/debugger probe.

### Step 4: Surgical Boundary Demarcation & Patch Application
- Apply the smallest viable diff with **zero collateral edits**:
  - Do NOT reformat untouched lines, rename unrelated variables, or alter unrelated comments/docstrings.
  - Fix the root cause (e.g., off-by-one, race condition, null propagation), never swallow errors with empty `catch` blocks.
  ```python
  # Before (buggy: off-by-one on boundary condition)
  def get_latest_item(items: list):
      return items[len(items)]  # IndexError

  # After (surgical fix: bounds check, identical signature)
  def get_latest_item(items: list):
      return items[-1] if items else None
  ```

### Step 5: Diff Audit & Full Regression Verification
- Audit the diff surface area and run both the reproducer and the full test suite:
  ```bash
  git diff --stat
  git diff --shortstat
  pytest || npm test || cargo test
  ```

## 4. Efficiency, Effectiveness & Creativity
- **Binary Search with `git bisect`**: For regressions without an obvious commit, use `git bisect start HEAD <good_commit>` with a one-liner test script to pinpoint the exact breaking commit in $O(\log N)$ steps.
- **AST / Symbol Search First**: Use `rg -n "symbol_name"` to jump directly to definitions and call sites instead of reading entire files.
- **Contract Freezing**: Preserve all existing public API signatures, parameters, and return types so downstream callers remain unaffected.

## 5. Verification Gates & Quality Standards
- **Repro Gate**: The bug is deterministically reproduced (failing test) *before* the patch is applied.
- **Fix Gate**: The reproducer test turns GREEN *after* the patch.
- **Regression Gate**: 100% of previously passing tests continue to pass with zero skipped or relaxed assertions.
- **Diff Hygiene Gate**: `git diff --stat` shows only files directly required for the fix and its regression test.

## 6. Anti-Patterns & Edge Cases
- **Symptom Suppression**: Wrapping a buggy call in `try { ... } catch (e) {}` or adding arbitrary `sleep()` calls to hide race conditions.
- **Drive-By Refactoring**: Rewriting surrounding functions, changing import ordering, or running auto-formatters on the whole file during a bugfix.
- **Flaky / Timing-Dependent Bugs**: If a bug only reproduces under concurrency, use stress loops (`pytest --count=50` or `go test -race -count=100`) to prove the fix holds deterministically.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Hypothesis Over Guessing**: Reproduce deterministically, isolate the smallest failing case, read real stack traces/logs, and test *one* falsifiable hypothesis at a time.
- **Surgical Fix, Zero Collateral**: Fix the true root cause with the minimal diff—never silence exceptions, add arbitrary sleeps, or refactor unrelated code mid-debug.
- **Regression Lock**: Leave behind a fast test proving the exact bug cannot silently return.
