---
name: task-surgical-bugfix
description: Fix a specific software bug with minimal, targeted changes without any collateral refactoring, unintended behavioral modifications, or stylistic disruption. [Consolidated Master Skill: root-cause-debugging]
---

# Master Surgical Bugfix Engineering

> [!NOTE]
> **Consolidated Master Workflow**: This skill is the minimal-diff execution mode of [root-cause-debugging](../root-cause-debugging/SKILL.md). All surgical bugfix discipline, causal hypothesis isolation, minimal diff guarantees, and regression testing rules are executed through the unified debugging engine.

## 1. Intended Role & Domain
- **Primary Domain**: Root-Cause Debugging & Minimal-Diff Defect Resolution
- **Target Roles**: Staff Software Engineer, Incident Responder, Maintainer
- **Architectural Layer**: Any (Backend, Frontend, CLI, Libraries)
- **Supported Invocations**: `/task-surgical-bugfix`, `/root-cause-debugging`, `/debug`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "surgical bugfix", "fix this bug without refactoring", "minimal diff fix", "hotfix".
- **Contextual Inferences**: Production hotfixes, fragile legacy codebases, or strict PRs where unrelated formatting/renames are forbidden.
- **Explicit Exclusions**:
  - Do **NOT** use for greenfield feature work -> use `/task-decomposition`.
  - Do **NOT** use for broad architectural redesigns -> use `/architecture-system-design-review`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Reproduce & Establish Baseline
Never edit code before reproducing the failure:
```bash
# Check recent commits or linked GitHub issue context
git log -n 5 --oneline; gh issue view <number> 2>$null
# Run the failing test or reproduction command
npm test -- <failing-test-file>   # or pytest <path>::<test_name>
```
Capture the exact stack trace, error message, and failing assertion. If the failure involves a third-party library or runtime quirk, use `search_web` to check known issues or breaking changes.

### Step 2 - Causal Hypothesis & Scope Lockdown
Trace the execution path from symptom to root cause:
- Use `rg -n "<symbol>"` to locate the exact call site and state mutation.
- Formulate a falsifiable hypothesis: *"X fails because Y is null/stale when Z occurs."*
- **Collateral Boundary**: Explicitly forbid touching unrelated functions, imports, comments, or formatting.

### Step 3 - Surgical Patch Application
Apply the smallest possible fix that resolves the root cause (e.g., guarding a null dereference, fixing an off-by-one boundary, correcting an async race).

### Step 4 - Regression Test & Diff Audit
Add a dedicated regression test that fails without the patch and passes with it, then audit the diff:
```bash
git diff --stat
git diff
```

## 4. Efficiency, Effectiveness & Creativity
- **Binary Search Isolation**: Use `git bisect` or targeted log/assertion probes to narrow down the exact commit or line in seconds.
- **Minimal Surface Area**: A 3-line fix with a 10-line regression test is infinitely superior to a 200-line "cleanup" that risks new regressions.

## 5. Verification Gates & Quality Standards
- **Reproduction Flips**: The previously failing test/repro now passes 100%.
- **Full Suite Green**: No regressions introduced across the broader test suite.
- **Diff Hygiene**: `git diff --stat` shows only the target file(s) and regression test file(s)—zero unrelated whitespace or formatting churn.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Symptom Masking**: Wrapping a buggy call in `try/catch { return null; }` without fixing why it threw.
- **Anti-Pattern — Drive-By Refactoring**: Renaming variables or reformatting surrounding functions during a bugfix.
- **Edge Case — Flaky Async/Timing Bugs**: Do not "fix" race conditions with arbitrary `setTimeout`/`sleep`; synchronize on the actual promise, event, or state transition.
