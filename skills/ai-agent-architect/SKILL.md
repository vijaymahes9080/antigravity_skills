---
name: ai-agent-architect
description: Design and implement reliable autonomous AI agents, tool-calling reliability, ReAct reasoning loops, LangGraph state machines, multi-turn error recovery, and evaluation guardrails.
---

# Master AI Agent Architecture & Multi-Agent Orchestration

## 1. Intended Role & Domain
- **Primary Domain**: Artificial Intelligence & Agentic Systems Engineering
- **Target Roles**: AI Agent Developer, Multi-Agent Systems Engineer, Generative AI Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "build ai agent", "agentic workflow", "tool-calling reliability", "react loop", "langgraph", "multi-agent orchestration", "agent memory".
- **Contextual Inferences**: LLM applications with autonomous tool execution, state persistence, or multi-agent swarms.
- **Chained Predecessors**: `task-decomposition`.
- **Explicit Exclusions**:
  - Do NOT use for simple single-shot text completion without tool-use/agency, or training neural networks from scratch.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Stack, SDK & Dependency Verification
- Verify installed agentic frameworks and schema validators:
  ```bash
  python -c "import langchain, langgraph, pydantic; print('Agent stack verified')" 2>/dev/null || echo "Custom agent stack"
  ```
- Use `search_web` to check current LangGraph/OpenAI/Anthropic tool-calling APIs and structured-output schemas, since agent SDKs evolve rapidly.

### Step 2: Immutable State & Strict Tool Contracts
- Define typed state (`TypedDict` / Pydantic) and atomic, single-responsibility tools with strict argument schemas:
  ```python
  from typing import Annotated, Sequence, TypedDict
  import operator
  from pydantic import BaseModel, Field

  class AgentState(TypedDict):
      messages: Annotated[Sequence[dict], operator.add]
      current_step: int
      is_complete: bool

  class SearchToolArgs(BaseModel):
      query: str = Field(description="Search term without punctuation")
      max_results: int = Field(default=5, ge=1, le=20)
  ```

### Step 3: Bounded ReAct / State Machine Loop
- Implement `Plan → Reason → Act → Observe → Reflect` with a hard `max_iterations` guard (e.g., `10`) and human-in-the-loop confirmation before destructive production mutations.
- Catch `ValidationError` / tool exceptions and return structured error feedback so the model self-corrects.

## 4. Efficiency, Effectiveness & Creativity
- **Sliding-Window Context Compaction**: Summarize older turns when approaching token budgets instead of truncating recent tool outputs.
- **Prompt Injection Defense**: Sanitize untrusted web/tool outputs and isolate agent execution in sandboxed containers without unrestricted root shell access.

## 5. Verification Gates & Quality Standards
- **Tool Dispatch Gate**:
  ```bash
  pytest tests/test_agent_tools.py -v
  ```
- **Trajectory Evaluation Gate**: Evaluate task completion, schema adherence, and self-correction within 2 retries across representative mock scenarios.

## 6. Anti-Patterns & Edge Cases
- **Unbounded Loops**: Missing `max_iterations` or termination conditions, causing runaway token burn.
- **God-Tools**: Exposing a single `run_anything(cmd)` tool instead of narrow, typed, idempotent tools.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Context Engineering as Systems Architecture**: Treat the LLM context window like scarce L1 cache—use progressive disclosure, disk-backed tool outputs (e.g., `playwright-cli`), and explicit compaction checkpoints.
- **Durable Execution & Human Gates**: Checkpoint state between irreversible actions, enforce typed tool contracts, bound retry loops with circuit breakers, and require explicit approval before destructive mutations.
- **Eval-Driven Agency**: Never ship a prompt or tool change on vibes alone—run deterministic task evals, track tool-call accuracy and token cost per solved task, and defend against indirect prompt injection in every retrieved payload.
