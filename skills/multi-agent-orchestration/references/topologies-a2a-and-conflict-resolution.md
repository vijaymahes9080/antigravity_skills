# Topologies, A2A Protocol & Conflict Resolution

Select the lightest topology that solves the bottleneck, and pair horizontal Agent2Agent (A2A) delegation with explicit resource ownership.

## 1. Topology Selection Matrix

| Topology | Latency Profile | Cost Multiplier | Use When | Avoid When |
| :--- | :--- | :--- | :--- | :--- |
| **Single Agent + Sub-Tools** | Lowest (`1x`) | `1x` | Tasks fit <30k working context with <=12 clear tools | Do not split just for persona flavor |
| **Deterministic DAG** | Predictable (`sum(stages)`) | `1x–1.5x` | Fixed pipeline (Ingest -> Extract -> Validate -> Publish) | Requires dynamic backtracking |
| **Parallel Fan-Out / Map-Reduce** | Fast (`max(branch)`) | `N` branches | Auditing 8 independent modules or running 5 search queries simultaneously | Branches must mutate shared files/state |
| **Hierarchical Supervisor** | Medium-High | `2x–4x` | Dynamic routing across 3–6 specialists with iterative QA | Worker tasks are trivial (<2 steps) |
| **Peer Swarm / A2A Mesh** | Variable | High (`3x+`) | Cross-org or independent microservice agents exposing A2A Agent Cards | Tight low-latency inner loops |

## 2. A2A (Agent2Agent) vs. MCP Architectural Split
- **MCP (Vertical)**: Connects an agent to *passive capabilities* (SQL queries, filesystem, APIs, vector stores).
- **A2A (Horizontal)**: Connects an orchestrator to *autonomous peer agents* hosted across separate services/frameworks:
  - Peer publishes an **Agent Card** (`/.well-known/agent.json`) declaring skills, input/output schemas, and auth requirements.
  - Caller submits a stateful **Task** with unique `taskId` and receives structured artifacts or lifecycle states (`working`, `input-required`, `completed`, `failed`).
  - Pass **signed auth context / scoped delegation tokens**—never trust a peer agent's self-reported tenant identity without verifying caller credentials.

## 3. Disjoint Ownership & Conflict Resolution
1. **Static Partition Table**: Before launching parallel implementer subagents, bind each agent to an exact directory/file allowlist (`owned_paths`) and reject any diff touching unowned paths at the barrier gate.
2. **Critic-Builder Tie-Breaking**: When a Critic rejects a Builder's output twice (`reject_count >= 2`), do *not* loop endlessly—either:
   - Escalate to human operator with both diffs + disagreement summary, or
   - Invoke a third stateless Arbiter node with read-only access to the original spec (`ORIGINAL_REQUEST.md`).
3. **Quorum Consensus (High-Risk Decisions)**: For high-stakes classification or code security sign-off, run 2–3 heterogeneous models/prompts independently and require unanimous or majority agreement; surface any split decision for review.
