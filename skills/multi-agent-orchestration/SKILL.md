---
name: multi-agent-orchestration
description: Multi-agent coordination topologies (DAG, hierarchical supervisor, swarm, parallel fan-out), A2A (Agent2Agent) & MCP protocols, LangGraph durable state graphs, disjoint ownership locks, conflict resolution, and runaway budget guards.
---

# Multi-Agent Orchestration

Never spawn multiple agents for theatrical roleplay ("CEO agent talks to Intern agent"). Add a second agent *only* when you need **isolated context windows**, **independent parallel fan-out**, or **adversarial separation of duties** (builder vs. independent verifier).

## 1. Scope & Routing Boundaries
- **Use for**: Multi-agent coordination topologies, LangGraph multi-node `StateGraph` design, horizontal **A2A (Agent2Agent)** delegation combined with vertical **MCP** tool access, disjoint mutable-resource ownership, consensus/conflict resolution, and system-wide loop/budget guards.
- **Do NOT use for**: Single-agent ReAct tool loops (`ai-agent-architect`), non-AI deterministic shell/cron scripts (`workflow-automation-scripting`), or standalone adversarial safety red-teaming (`ai-evaluation-safety`).

## 2. Veteran Mental Model: Minimum Viable Topology & Blackboard Artifacts
Every extra agent hop multiplies latency, token spend, and "telephone-game" paraphrase loss. Apply three architectural laws:
1. **Single-Agent Baseline First**: Prove a single agent with clean tools cannot hold the required context or latency budget before splitting into a graph.
2. **Artifact-Over-Transcript Handoffs**: Pass structured Pydantic state, file paths, or typed blackboards between agents—never dump Agent A's 30-turn raw chat transcript into Agent B's prompt.
3. **Disjoint Write Ownership**: Two parallel workers must never mutate the same file, database row, or PR branch concurrently; assign explicit owned scopes and merge deterministically at a barrier node.

## 3. Orchestration Architecture & Protocol Stack

### Step 1: Inspect Existing Graphs & Choose Topology
```powershell
python -c "import pathlib, re; pat=re.compile(r'StateGraph|Send\(|autogen|crewai|a2a|mcp', re.I); hits=[f'{p}:{i+1}' for p in pathlib.Path('.').rglob('*.py') if '.venv' not in p.parts for i,l in enumerate(p.read_text(errors='ignore').splitlines()) if pat.search(l)]; print('\n'.join(hits[:25]))"
```
Pick the simplest topology from [references/topologies-a2a-and-conflict-resolution.md](references/topologies-a2a-and-conflict-resolution.md): **Deterministic DAG** -> **Parallel Map-Reduce (`Send`)** -> **Hierarchical Supervisor** -> **A2A Peer Delegation**.

### Step 2: Implement Bounded State Graph with Hard Budget Guards
Include monotonic hop counters, token/cost accumulators, and explicit `ESCALATE_HUMAN` termination edges (see [references/durable-state-graphs-and-budget-guards.md](references/durable-state-graphs-and-budget-guards.md)):

```python
import operator
from typing import Annotated, Literal, Sequence, TypedDict
from langgraph.graph import END, StateGraph

class SwarmState(TypedDict):
    artifacts: Annotated[Sequence[dict], operator.add]
    hop_count: int
    tokens_spent: int
    next_actor: Literal["researcher", "implementer", "reviewer", "FINISH", "ESCALATE"]

MAX_HOPS = 12
MAX_TOKENS = 120_000

def supervisor_router(state: SwarmState) -> dict:
    if state["hop_count"] >= MAX_HOPS or state["tokens_spent"] >= MAX_TOKENS:
        return {"next_actor": "ESCALATE", "hop_count": state["hop_count"] + 1}
    last = state["artifacts"][-1] if state["artifacts"] else {}
    if last.get("verdict") == "PASS":
        return {"next_actor": "FINISH", "hop_count": state["hop_count"] + 1}
    target = "reviewer" if last.get("type") == "patch" else "implementer"
    return {"next_actor": target, "hop_count": state["hop_count"] + 1}

graph = StateGraph(SwarmState)
graph.add_node("supervisor", supervisor_router)
graph.add_node("implementer", lambda s: {"artifacts": [{"type": "patch", "path": "src/fix.py"}]})
graph.add_node("reviewer", lambda s: {"artifacts": [{"type": "review", "verdict": "PASS"}]})
graph.set_entry_point("supervisor")
graph.add_conditional_edges(
    "supervisor",
    lambda s: s["next_actor"],
    {"implementer": "implementer", "reviewer": "reviewer", "FINISH": END, "ESCALATE": END},
)
graph.add_edge("implementer", "supervisor")
graph.add_edge("reviewer", "supervisor")
orchestrator = graph.compile()
```

### Step 3: Separate A2A Horizontal Handoffs from MCP Vertical Tools
- **Vertical (`MCP`)**: Agent -> local/remote tools, DBs, and files.
- **Horizontal (`A2A`)**: Orchestrator -> external specialist agent via Agent Card capabilities, typed task payloads, and async task state (`submitted`, `working`, `input-required`, `completed`, `failed`).

## 4. Failure-Mode Matrix & War Stories

| Failure Mode | Production Symptom | Root Cause | Hard Mitigation |
| :--- | :--- | :--- | :--- |
| **Infinite Critic-Builder Ping-Pong** | Coder & Reviewer bounce 40 rounds over formatting nits | Unbounded cycle with no hop budget or severity threshold | Hard `MAX_HOPS` + `MAX_TOKENS` guard; route >2 rejections to `ESCALATE` |
| **Telephone-Game Drift** | Final report invents requirements absent from user prompt | Agent A paraphrases to B, B to C without immutable source spec | Pin immutable `spec_uri` / `original_request` in read-only blackboard root |
| **Parallel File Clobbering** | Fan-out workers overwrite each other's edits silently | Concurrent subagents share writable workspace without locks | Enforce disjoint file-ownership table or isolated git worktrees + merge node |
| **Cost Amplification ($N \times T$)** | Latency & spend jump 6× with no quality gain | 5 subagents all re-reading 40k shared context per turn | Pass compact typed summaries + pointers; share prefix-cached instructions |
| **Silent Worker Deadlock** | Orchestrator hangs forever awaiting subagent reply | Async worker crashed without emitting terminal failure event | Per-task lease timeout + heartbeat + dead-letter transition to `failed` |

## 5. Verification Gates & Distributed Tracing
- **Termination Guarantee Test**: Run `pytest tests/test_graph_termination.py -v` injecting stuck `"REJECT"` reviewer verdicts and verify 100% deterministic exit via `ESCALATE` within `MAX_HOPS`.
- **Isolated Node Contracts**: Unit-test every node function with synthetic `SwarmState` fixtures; verify parallel fan-out scopes never share mutable output paths.
- **OpenTelemetry Parent-Child Spans**: Propagate `traceparent` across `invoke_agent` spans (marking `gen_ai.agent.invocation.root=true` on the entry orchestrator) so multi-agent loops and token totals aggregate in one trace waterfall.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me` (Topology & Ownership Interrogation)**: Ask one question at a time with defaults: (1) *Why does this require multiple agents instead of one well-tooled agent (parallel speed, context isolation, or adversarial review)?* (2) *What is the strict disjoint write-ownership boundary per worker?* (3) *What hard hop count, USD cap, and escalation path halt non-converging loops?*
- **`/boost` (Deep Reasoning Escalation)**: Invoke `/boost` when designing complex cyclic consensus protocols (Byzantine/critic disagreements), debugging cross-agent distributed deadlocks, or partitioning large codebases for parallel fan-out without merge conflicts.
- **`/learn` (Post-Incident Capture)**: Whenever a swarm exhibits ping-pong oscillation, context loss across handoffs, or concurrent write collisions, capture the topology anti-pattern and invariant in `learning_proposal.md`.
- **`/automatic-choose-skills` Handoffs**:
  - Designing individual agent tool contracts & checkpointers -> `ai-agent-architect`
  - Building MCP servers for vertical tool exposure -> `mcp-server-developer`
  - End-to-end trajectory & adversarial safety evals -> `ai-evaluation-safety`
  - Policy-governed mandate/approval execution -> `deepseek-superagent`
  - Fresh-eyed elephant-goldfish spec review -> `google-elephant-goldfish`
  - Breaking epics into disjoint dependency-ordered stages -> `task-decomposition`
