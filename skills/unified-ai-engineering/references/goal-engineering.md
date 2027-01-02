# Goal Engineering

Goal engineering translates ambiguous human intent into a verifiable, conflict-checked **Goal Contract** ([templates/goal-contract.json](../templates/goal-contract.json)). Optimize for the user's **intended outcome**, not merely literal output volume.

## 1. Goal Contract Components

Every non-trivial task (`DEEP`, `AGENTIC`, `MULTI-AGENT`, `AUTONOMOUS`, `VERIFIED`) defines:
- **Primary objective** & underlying **user intent**
- **Expected deliverables** (exact files, schemas, answers, or behaviors)
- **Scope** (explicitly included and excluded items)
- **Functional** & **non-functional requirements** (security, performance, portability, maintainability)
- **Constraints** (stack, zero-dependency, time, budget, read-only boundaries)
- **Priorities** (must-have vs. should-have vs. nice-to-have)
- **Dependencies** (prerequisites, runtime access, approvals)
- **Acceptance criteria** (binary or quantitatively testable conditions)
- **Verification methods** (exact command, test, citation check, or independent review)
- **Risk boundaries** (irreversible actions requiring approval)
- **Resource budgets** & **completion conditions**

## 2. Decomposition & Scheduling

1. **Hierarchical Decomposition**: Break primary objective into subgoals until each subgoal has one clear owner and verifiable exit gate.
2. **Dependency Graph (DAG)**: Identify prerequisites explicitly so independent subgoals run in parallel and dependent stages wait for verified outputs.
3. **Priority Scheduling**: Execute highest-risk / highest-uncertainty blockers early (fail-fast) before polishing low-risk details.

## 3. Conflict Detection & Multi-Objective Optimization

Explicitly scan for competing goals:
- *Speed vs. Rigor* (e.g., quick prototype vs. full security audit)
- *Simplicity vs. Extensibility* (YAGNI vs. plugin architecture)
- *Cost/Latency vs. Accuracy* (small fast model vs. reasoning model)
- *Autonomy vs. Safety* (auto-executing mutations vs. approval gates)

**Rule**: When requirements conflict, surface the trade-off and present concrete options with a `(Recommended)` default — never silently pick a side that changes the user's outcome.

## 4. Progress & Goal-Drift Detection

At every phase transition and loop checkpoint, compare current work against the locked `goal-contract.json`:
- Are we still solving the primary objective?
- Have we introduced unrequested abstractions, unrelated edits, or gold-plating?
- Are all acceptance criteria intact and unweakened?
- What percentage/count of must-have criteria are *verified* (not merely claimed)?

If drift is detected, prune tangential work or trigger dynamic replanning with explicit rationale.
