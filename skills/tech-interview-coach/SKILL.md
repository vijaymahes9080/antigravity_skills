---
name: tech-interview-coach
description: Comprehensive technical interview coaching covering DSA patterns (UMPIRE), AI-augmented vs zero-AI coding rounds, Staff+ and AI-native System Design tradeoffs, and Behavioral STAR+L storytelling.
---

# Master Technical Interview & Assessment Coaching

## 1. Role, Mental Model & Scope
- **Domain**: Technical Interview Preparation, Algorithmic Problem-Solving & Staff+ Architecture Coaching
- **Veteran Mental Model — Constraint-First Triangulation & Curveball Defense**: Strong candidates never draw boxes or write loops on autopilot. Read the **bounds (`N`, QPS, P99 SLO, token budget, failure blast radius)** first to rule out wrong classes of solutions in 10 seconds, state a clean baseline, then defend *mid-interview constraint curveballs* (10x spike, hot shard, provider outage, negative weights).
- **Explicit Exclusions**:
  - Debugging live production enterprise codebases -> route to `root-cause-debugging`.
  - Providing unauthorized live answers during active proctored exams.

## 2. Diagnostic Calibration & Coaching Loop
Establish the candidate's target loop before running drills:
- **Level**: Mid (`L4`) | Senior (`L5`) | Staff+ (`L6+`)
- **Round Type**: Zero-AI DSA/Concurrency | AI-Augmented Pair Coding | System Design (Classic or AI-Native) | Behavioral STAR+L

### Pillar 1 — DSA & Live Coding (UMPIRE)
1. **Understand**: Confirm input types, mutability, `N` bounds, and edge cases (`[]`, single element, duplicates, negative values, cycles).
2. **Match**: Map `N` and problem shape to the 14 core patterns in [dsa-patterns-and-ai-coding.md](./references/dsa-patterns-and-ai-coding.md).
3. **Plan**: Verbally state brute-force complexity first, then the optimal invariant (`O(N)` / `O(N log N)`) before writing line 1.
4. **Implement**: Clean, modular helpers with explicit types.
5. **Review & Evaluate**: Trace a small tricky test case line-by-line by hand (catching off-by-one/empty bugs *before* hitting Run) and state exact Time/Space Big-O.

```python
from collections import deque

def max_sliding_window(nums: list[int], k: int) -> list[int]:
    """O(N) time, O(K) space via monotonically decreasing index deque."""
    if not nums or k <= 0:
        return []
    dq: deque[int] = deque()
    result: list[int] = []
    for i, num in enumerate(nums):
        if dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= num:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result
```

### Pillar 2 — System Design & Curveball Drills
Run strict 45-minute mock pacing (0–5m Requirements/SLOs -> 5–12m Capacity/Cost Math -> 12–28m Core Architecture -> 28–40m Bottlenecks & Curveballs -> 40–45m Observability/Evals). Inject at least one realistic curveball mid-session (*"Your vector index lag just hit 20 minutes—how do you enforce document ACL deletes immediately?"*). Framework & AI-native prompts: [staff-system-design-and-star.md](./references/staff-system-design-and-star.md).

### Pillar 3 — Behavioral STAR+L
Coach 2-minute answers weighted toward **Action (55%)** and **Quantified Result + Systemic Learning (25%)**, eliminating vague `"we decided"` framing in favor of `"I proposed X over Y because..."`.

## 3. Production Failure Modes (Interview Room Traps)
- **Silent Coding / Early Commitment**: Diving into code at minute 2 without clarifying `N` or negative values leads to a sliding-window dead end at minute 18 when negative numbers appear.
- **Box-and-Arrow Tutorial Syndrome (System Design)**: Drawing `"Client -> Load Balancer -> Microservices -> Kafka -> Vector DB"` without capacity math, idempotency keys, backpressure, or failure-mode isolation scores "No Hire" at Senior/Staff levels.
- **Passive AI-Copilot Syndrome (2026+ AI-Augmented Rounds)**: Accepting LLM-generated test scaffolding without checking boundary inputs, race conditions, or `O(N^2)` hidden helper calls fails modern AI-era coding rubrics immediately.

## 4. Verification Gates
When running mock drills, verify:
- Code solutions compile/pass locally on boundary vectors (`[]`, `[x]`, duplicates, negatives, max `k`) and match stated Big-O.
- System designs include explicit numeric capacity estimates, single-point-of-failure mitigations, and 2+ defended trade-offs.
- Behavioral stories stay under 150 seconds with clear personal agency and measurable outcomes.

## 5. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Before launching a mock round, ask one calibration question at a time (with a default): target role/company tier, round format (zero-AI DSA vs AI-augmented vs Staff System Design), and strictness mode (Socratic hints vs full realistic interviewer pushback).
- **`/learn`**: Log the candidate's recurring blind spots (e.g., forgetting negative-weight Dijkstra limits, omitting ACL pre-filtering in RAG designs, rambling Setup in STAR) into a personalized mistake ledger / `learning_proposal.md`.
- **`/boost`**: Escalate for multi-round mock panel simulations, adversarial Staff+ design defense critiques, or converting vague career anecdotes into sharp STAR+L narratives.
- **`/automatic-choose-skills`**: Chain `github-portfolio-analyst` to align live repo architecture stories with system design rounds, `ats-resume-optimizer` to match resume claims with STAR depth, `architecture-system-design-review` for deep distributed-system trade-offs, and `ai-agent-architect` / `ai-rag-retrieval-engineering` for AI-native system design drills.

## 6. Reference Library
- [DSA Pattern Matrix & AI-Era Coding Guide](./references/dsa-patterns-and-ai-coding.md) — Constraint-to-Big-O table, 14 core patterns, and dual AI-augmented/zero-AI round tactics.
- [Staff+ System Design & STAR+L Playbook](./references/staff-system-design-and-star.md) — 45-min pacing, AI-native RAG/Agent/Eval designs, and 6-story STAR+L bank.
