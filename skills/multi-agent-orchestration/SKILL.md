---
name: multi-agent-orchestration
description: Multi-agent coordination topologies (hierarchical supervisor, swarm, peer-to-peer), LangGraph state graphs, AutoGen, CrewAI, inter-agent communication protocols, task delegation, and conflict resolution.
---

# Master Multi-Agent Orchestration & Distributed AI Topologies

## 1. Intended Role & Domain
- **Primary Domain**: Agentic AI & Multi-Agent Orchestration
- **Target Roles**: Multi-Agent Systems Architect, AI Orchestration Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"multi-agent system"`, `"langgraph multi-agent"`, `"agent swarm"`, `"hierarchical supervisor"`, `"autogen"`, `"crewai"`, `"inter-agent protocol"`, `"agent delegation"`.
- **Contextual Inferences**: Coordinating specialized agents (researcher, coder, reviewer, tester) with shared state, handoffs, and consensus gates.
- **Explicit Exclusions**:
  - Single isolated ReAct tool-calling loop -> use `ai-agent-architect`.
  - Deterministic non-AI automation scripts -> use `workflow-automation-scripting`.

## 3. Real-Time Execution & Research Workflow
1. **Inspect Existing Orchestrators**:
   ```bash
   grep -rnE "(StateGraph|LangGraph|autogen|crewai|AgentExecutor)" . 2>/dev/null | head -n 25
   ```
2. **Select Topology**:
   - **Hierarchical Supervisor**: Central router delegates and evaluates worker outputs.
   - **Swarm / Peer-to-Peer**: Dynamic intent-based handoffs.
   - **Sequential DAG**: Fixed pipeline with review gates.
3. **Implement Typed State Graph (LangGraph)**:
   ```python
   import operator
   from typing import Annotated, Sequence, TypedDict, Literal
   from langgraph.graph import StateGraph, END

   class AgentState(TypedDict):
       messages: Annotated[Sequence[str], operator.add]
       next_step: str
       iteration_count: Annotated[int, operator.add]

   def supervisor_node(state: AgentState):
       if state.get("iteration_count", 0) >= 10:
           return {"next_step": "FINISH", "messages": ["[Supervisor] Max turns reached."], "iteration_count": 1}
       last = state["messages"][-1] if state["messages"] else ""
       if "approved" in last.lower():
           return {"next_step": "FINISH", "messages": ["[Supervisor] Done."], "iteration_count": 1}
       return {"next_step": "coder", "messages": ["[Supervisor] Routing to coder."], "iteration_count": 1}

   workflow = StateGraph(AgentState)
   workflow.add_node("supervisor", supervisor_node)
   workflow.add_node("coder", lambda s: {"messages": ["[Coder] Implemented."], "iteration_count": 0})
   workflow.set_entry_point("supervisor")
   workflow.add_conditional_edges("supervisor", lambda s: s["next_step"], {"coder": "coder", "FINISH": END})
   workflow.add_edge("coder", "supervisor")
   app = workflow.compile()
   ```
4. **Isolate Tools & Context**: Grant file-write tools only to Coder, test-runner tools only to QA, and isolate subagent context windows.

## 4. Efficiency, Effectiveness & Creativity
- **Strict Step Budgets**: Enforce `iteration_count` caps (e.g., max 10–15 turns) and explicit `FINISH` / `ESCALATE_TO_HUMAN` states.
- **Sandboxed Execution**: Run generated code in isolated containers with zero host filesystem access.
- **Live Framework & API Check**: Use `search_web` to verify latest `langgraph` / `autogen` / `crewai` breaking API changes before writing state-graph wiring.

## 5. Verification Gates & Quality Standards
- State graph terminates cleanly at `END` in 100% of test runs.
- Unit-test each node in isolation with mock `AgentState` payloads.

## 6. Anti-Patterns & Edge Cases
- **Infinite Ping-Pong**: Without a hard `iteration_count` guard, supervisor <-> worker loops burn tokens indefinitely.
- **Context Explosion**: Passing full raw histories to every subagent degrades reasoning; pass summarized blackboard state.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Minimum Viable Topology**: Start with a single well-tooled agent; add supervisor/swarm/peer agents *only* when parallel specialization or isolated context genuinely cuts latency or errors.
- **Shared Artifact Contracts**: Pass crisp, typed artifacts/file paths between agents instead of unbounded raw transcripts—prevents telephone-game distortion and token explosions.
- **Deadlock & Budget Guards**: Enforce max hop counts, per-agent token budgets, explicit ownership of mutable files, and deterministic merge/conflict resolution.
