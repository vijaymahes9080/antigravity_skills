---
name: root-cause-debugging
description: Scientific hypothesis-driven root-cause analysis (RCA), deterministic reproduction, git bisect archaeology, stochastic delta debugging (ddmin) with OpenTelemetry trace correlation for flaky concurrency, minimal surgical diffs, and zero-collateral regression locking.
---

# Scientific Root-Cause Debugging & Surgical Bugfixing

## 1. Role, Scope & Handoffs
- **Domain**: Incident Triage, Fault Isolation, Concurrency/Heisenbug Archaeology & Minimal Patching
- **Supported Invocations**: `/root-cause-debugging`, `/task-surgical-bugfix`, `/debug`
- **Use This Skill For**: Failing tests, unhandled exceptions, production stack traces, regressions, memory/FD leaks, async context-propagation drops, and intermittent race conditions.
- **Explicit Exclusions & `/automatic-choose-skills` Handoffs**:
  - Whole-codebase architectural inventory without an active defect -> `repo-audit`.
  - Greenfield feature planning -> `task-decomposition`.
  - Browser JS heap snapshots or Core Web Vitals profiling -> `memory-leak-debugging` / `chrome-devtools`.
  - Expanding broader unit/property coverage after the fix lands -> `testing-unit-test-generation`.

## 2. Blast-Radius Interrogation (`/grill-me`)
Before touching any file during an incident or tricky regression, ask focused boundary questions one at a time:
1. **Repro & Environment Delta**: *"Does the failure reproduce on a clean local checkout, or only under production concurrency, specific OS/locale settings, or seeded state?"*
2. **Contract Invariant**: *"Which external caller behaviors, wire payloads, or database invariants MUST remain byte-for-byte unchanged by this patch?"*
3. **Roll-Forward vs. Rollback**: *"If production is bleeding right now, should we isolate and revert the offending commit via `git bisect` first, or ship a forward surgical fix?"*

## 3. 5-Step Scientific RCA Loop
1. **Lock a Deterministic Reproducer**:
   Isolate the minimal failing case *before* forming theories. If no test fails yet, write the smallest failing unit/integration test first.
   ```bash
   pytest tests/test_target.py -k "failing_case" -v
   npx vitest run path/to/file.test.ts -t "failing case"
   go test -v -race -run TestFailingCase ./pkg/...
   ```
2. **Archaeology (`git bisect` + `git log -S`) & Live Advisory Check**:
   - Check recent intent: `git log -S "suspectSymbol" -p -n 3` and `git blame -L start,end path/to/file`.
   - For regressions without an obvious culprit, automate binary search: `git bisect start HEAD <good_sha>` + `git bisect run <test_cmd>`.
   - If a failure crosses a third-party runtime/SDK upgrade, verify release notes or open issues with `search_web` before inventing workarounds.
3. **State One Falsifiable Hypothesis**:
   > *"Because event X arrives before state Y commits, field Z remains `None` when branch W executes."*
   Design a single targeted probe (assertion, debugger breakpoint, or OpenTelemetry span inspection) to falsify or confirm that hypothesis. Never stack three speculative edits at once.
4. **Surgical Diff (Zero Collateral Edits)**:
   Patch the root mechanism in the fewest lines possible. **Forbid** reformatting surrounding lines, renaming unrelated identifiers, altering untouched imports, swallowing errors (`catch {}`), or masking races with `sleep()`.
5. **Stress Verification & Diff Audit**:
   Run the new regression test, the full test suite (plus `-race` / `--count=50` for timing bugs), and inspect `git diff --stat` to prove zero collateral drift.

## 4. Veteran Failure Modes & 2026–2040 Diagnostic Models
- **Symptom-Masking Patches**: Wrapping a `NullPointerException` or `KeyError` in a fallback `if x is None: return []` hides corrupted upstream invariants and turns a loud crash into silent billing/data corruption three stages downstream.
- **Heisenbug Observability Collapse**: Adding `console.log` or debugger pauses alters thread scheduling and makes race conditions vanish. Use **Stochastic Delta Debugging (`ddmin`)** combined with **OpenTelemetry trace/span correlation** (see reference) to shrink concurrent event schedules statistically instead of guessing.
- **Async Context Loss**: Across promises, thread pools, or message queues, dropped `trace_id` / `AsyncLocalStorage` / Python `contextvars` bindings cause tenant or auth context bleed—always verify context propagation boundaries.
- **Clock & Locale Traps**: Bugs appearing only at midnight UTC, DST transitions, leap years, or non-ASCII collation require frozen-clock + boundary parameterization in the permanent regression test.

## 5. Escalation & Regression Capture (`/boost`, `/learn`)
- **Escalate via `/boost`**: Invoke `/boost` when facing non-deterministic Heisenbugs, cross-service distributed deadlocks, compiler/allocator UB, or multi-hop OTel trace divergence.
- **Capture via `/learn`**: Every resolved production or CI defect MUST leave behind (a) a fast deterministic regression test that fails without the patch, and (b) a root-cause pattern note in `learning_proposal.md` if the defect class can recur elsewhere in the repo.

## 6. Reference & Verification Gate
- [delta-debugging-and-otel-rca.md](./references/delta-debugging-and-otel-rca.md) — Automated `git bisect run`, stochastic `ddmin` schedule reduction, OpenTelemetry span divergence probes, and race-condition stress commands.

**Verification Gate**:
- Reproducer test fails *before* patch and passes *after* patch (`100%` pass across stress iterations for concurrency bugs).
- `git diff --stat` contains strictly the minimal fix and its regression test—zero drive-by edits.
