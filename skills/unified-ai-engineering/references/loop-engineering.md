# Loop Engineering

Loop engineering governs **bounded, self-correcting execution** so agents converge on verified outcomes instead of looping indefinitely or silently degrading standards.

## 1. Core Execution Cycle

```text
Understand → Plan → Execute → Observe → Evaluate → Diagnose → Correct → Verify → Complete
```

Every iteration **must** declare six fields:
1. **Objective**: Single concrete subgoal for this iteration.
2. **Action**: Minimal tool call, edit, or synthesis step.
3. **Observation**: Raw verifiable output (stdout, diff, test report, source quote).
4. **Evaluation**: Pass/fail check against objective criteria.
5. **Improvement Target**: Specific delta required if failing.
6. **Termination Condition**: When to exit the loop (`PASS`, `BUDGET_EXHAUSTED`, `STALLED`, `ESCALATE`).

## 2. Supported Loop Archetypes

- **Plan-and-Execute**: Decompose upfront, execute sequentially/parallel, replan only on verified blockers.
- **Generate-and-Verify**: Draft artifact → run deterministic validator/checker → patch exact defects.
- **Research-and-Refine**: Form hypothesis → gather primary sources → update claim ledger → surface gaps.
- **Test-Driven Development (TDD)**: Write failing test → implement minimal fix → confirm green → check regressions.
- **Critic / Evaluator Loop**: Independent fresh-context review of output against acceptance criteria before release.
- **Error-Recovery Loop**: Classify failure → apply targeted fix → re-verify affected scope → switch strategy if repeated.

## 3. Anti-Stall & Strategy Switching

Track a compact **failure signature** (`error_type + failing_target + root_cause_hint`).
- If the same signature occurs **twice**, do **not** retry the identical patch.
- Switch strategy: gather missing context, inspect underlying code/logs, decompose smaller, revert to last clean checkpoint, or escalate.

## 4. Mandatory Termination Rules

Stop immediately when **any** condition is met:
1. **Success**: All acceptance criteria pass verified evidence.
2. **Budget Exhausted**: Iteration cap, token budget, tool-call cap, or timeout reached.
3. **Stalled**: No measurable progress across consecutive strategy changes.
4. **Human Approval Required**: Conflicting requirements, destructive/irreversible actions, secret access, or scope expansion.

## 5. Integrity Invariant

**Never silently modify the original goal or weaken acceptance criteria/tests to declare success.** If a criterion appears infeasible or contradictory, halt and report the trade-off explicitly with options.
