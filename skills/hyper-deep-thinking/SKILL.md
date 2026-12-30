---
name: hyper-deep-thinking
description: Extreme-level, test-time-compute reasoning mode combining First-Principles Decomposition, Tree/Graph-of-Thoughts branching, MCTS-style backtracking, adversarial self-critique, and Process Reward Model (PRM) verification for the hardest engineering, math, and architectural problems.
---

# Hyper-Deep Thinking & Test-Time Compute Reasoning

## 1. Core Mental Model: Test-Time Compute Scaling Over First-Pass Intuition
Standard single-pass generation fails on multi-constraint, non-obvious, or adversarial problems because it commits to the first plausible token trajectory. **Hyper-Deep Thinking** trades inference-time compute for correctness by explicitly branching hypotheses, scoring intermediate steps (PRM-style), backtracking on dead ends, and running adversarial falsification before emitting a final answer.

## 2. Activation Boundaries & `/automatic-choose-skills` Handoffs
- **Activate For**: Hard algorithmic/math proofs, gnarly distributed-systems race conditions, multi-constraint architectural deadlocks, contradictory evidence reconciliation, and problems where first-pass reasoning is likely to miss edge cases.
- **Exclude**: Routine CRUD edits, simple lookups, or tasks with obvious deterministic solutions.
- **Handoffs**:
  - Escalate to `/boost` when deep thinking needs parallel subagent investigation or code execution.
  - Hand off to `root-cause-debugging` for `git bisect` / `ddmin` empirical isolation.
  - Hand off to `architecture-system-design-review` for MADR 4.0 and CI fitness-function enforcement.

## 3. Five-Phase Hyper-Deep Thinking Pipeline
1. **First-Principles & Constraint Stripping**: Strip analogies and surface assumptions. State the exact invariants, boundary conditions, and failure modes.
2. **Multi-Path Branching (Tree / Graph of Thoughts)**: Generate 2–4 genuinely distinct solution hypotheses or proof paths—never minor variations of the same idea. Merge complementary sub-solutions into a DAG (Graph-of-Thoughts) when helpful.
3. **Step-Level PRM Scoring & Backtracking**: Evaluate each intermediate step for logical validity, complexity, and edge-case survival. If a branch hits a contradiction or hidden cost, **backtrack explicitly** rather than patching a broken premise.
4. **Adversarial Self-Critique ("Wait" / Budget-Forcing)**: Before finalizing, run an explicit *"Wait—what if..."* pass: test extreme inputs ($0$, $1$, $\infty$, empty, concurrent, partial failure), check off-by-one/race conditions, and verify no unstated assumptions remain.
5. **Synthesis & Grounded Verification**: Emit the winning solution with explicit trade-offs, invariants, and a concrete verification command or proof check.

## 4. Open-Source Reasoning & Test-Time Compute References
- **Tree-of-Thoughts (ToT)**: `princeton-nlp/tree-of-thought-llm` — BFS/DFS thought branching, self-voting, and explicit backtracking.
- **Graph-of-Thoughts (GoT)**: Arbitrary DAG thought topologies supporting merging, splitting, and iterative refinement loops.
- **MCTS + Process Reward Models (PRMs)**: Rollout simulation and step-level reward scoring (`OpenR`, `mcts-agent`) to prune invalid reasoning paths early.
- **Native Test-Time Scaling & RLVR**: `deepseek-ai/DeepSeek-R1` (GRPO / emergent self-correction "aha moments") and `s1` (budget-forcing with explicit `"Wait"` continuation tokens).

## 5. Production Failure Modes
1. **Premature Convergence**: Falling in love with Branch 1 and using Branch 2/3 as strawmen. *Fix*: Require each branch to have a distinct mechanism.
2. **Infinite Reflection Loops**: Over-thinking trivial steps without new evidence. *Fix*: Cap reflection depth and ground claims in executable tests or math.
3. **Unverified "Aha" Moments**: Claiming a breakthrough without checking boundary conditions. *Fix*: Every conclusion must pass the Adversarial Self-Critique gate.

## 6. Verification Gate
- At least 2 distinct hypotheses/paths evaluated, explicit backtracking or falsification documented if a path failed, and a concrete verification check (test, proof, or invariant) attached to the final output.
