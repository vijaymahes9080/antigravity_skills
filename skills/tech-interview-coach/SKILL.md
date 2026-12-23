---
name: tech-interview-coach
description: Comprehensive technical interview preparation covering Data Structures & Algorithms (DSA), System Design tradeoffs, Behavioral interview mastery with the STAR method, and live coding assessment drills.
---

# Master Technical Interview & Assessment Coaching

## 1. Intended Role & Domain
- **Primary Domain**: Career & Technical Interview Preparation
- **Target Roles**: Technical Interview Coach, Staff Engineering Mentor, Coding Assessment Coach
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"technical interview prep"`, `"mock interview"`, `"leetcode coach"`, `"system design interview"`, `"behavioral star method"`, `"coding assessment practice"`, `"staff engineer interview"`.
- **Contextual Inferences**: Candidates preparing for technical screening, live pair-programming, or system design loops.
- **Chained Predecessors**: `ats-resume-optimizer`.
- **Explicit Exclusions**:
  - Production bug debugging in an active enterprise repository.
  - Generating unauthorized cheat sheets for live proctored exams.

## 3. Real-Time Execution & Research Workflow
1. **Diagnostic Baseline**:
   - Identify target level (Junior, Mid, Senior, Staff/Principal) and focus pillar: DSA, System Design, or Behavioral.
2. **DSA Coaching (UMPIRE Method)**:
   - **Understand**: Clarify constraints, input bounds, and edge cases (empty, null, duplicates, negatives).
   - **Match**: Map to core patterns (Sliding Window, Two Pointers, Monotonic Stack/Deque, BFS/DFS, TopoSort, DP).
   - **Plan**: State brute-force baseline, then optimize in pseudocode before coding.
   - **Implement**: Write clean, modular code.
   - **Review & Evaluate**: Dry-run on a concrete example and state exact Time/Space Big-O.
3. **System Design Coaching (4-Step Framework)**:
   - Scope & Requirements (QPS, storage, latency) → High-Level API & Data Model → Bottleneck Deep-Dive (sharding, caching, replication) → Failure Modes & CAP Tradeoffs.
4. **Behavioral STAR Coaching**:
   - Structure 2-minute narratives: Situation (15%), Task (15%), Action (50%), Result (20%, quantified).

```python
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """O(N) time, O(K) space via monotonically decreasing deque."""
    dq: deque[int] = deque()
    result: list[int] = []
    for i, num in enumerate(nums):
        if dq and dq[0] < i - k + 1:
            dq.popleft()
        while dq and nums[dq[-1]] < num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```

## 4. Efficiency, Effectiveness & Creativity
- **Pattern Recognition over Memorization**: Drill 12–15 core algorithmic patterns rather than 500 isolated problems.
- **Progressive Socratic Hints**: When a candidate stalls, give the smallest nudge ("What structure gives O(1) min/max?") rather than spoiling the full solution.
- **Constraint-Driven Complexity Guessing**: Teach candidates to read `N` bounds (`N <= 20` → backtracking/bitmask, `N <= 10^5` → `O(N log N)` or `O(N)`) to eliminate wrong approaches in 10 seconds.

## 5. Verification Gates & Quality Standards
- **Code Execution Gate**: Run candidate/example solutions against edge-case test vectors (`[]`, `[1]`, negative numbers, `k == len(nums)`) and verify Big-O claims.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Jumping straight into code without clarifying constraints or stating brute-force complexity.
- **Edge Case**: Candidate freezes under time pressure—switch to concrete small-input walkthroughs to rebuild momentum.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Think Out Loud With Structure**: Clarify constraints and edge cases *first*, state brute force briefly, optimize cleanly with complexity math, and dry-run tricky inputs before declaring victory.
- **Trade-Off Fluency in System Design**: Anchor designs in real numbers (QPS, storage, latency SLOs), evolve from simple v1 to scaled v2, and articulate bottlenecks honestly.
- **Compelling STAR Stories**: Ground behavioral answers in specific decisions, ownership, conflict resolution, and measurable lessons learned.
