---
name: ai-agent-architect
description: Design and implement production autonomous AI agents with typed tool contracts, durable execution (LangGraph checkpointers), MCP tool integration, context compaction, indirect prompt-injection defenses, and trajectory evaluation gates.
---

# AI Agent Architect

Architect single-loop and stateful autonomous agents where the model is an untrusted stochastic planner wrapped in deterministic state, strict schemas, and bounded blast radius.

## 1. Scope & Routing Boundaries
- **Use for**: Single-agent ReAct/plan-execute loops, typed tool-calling reliability, LangGraph durable state machines, MCP client integration, agent memory/compaction, and human-in-the-loop (HITL) approval gates.
- **Do NOT use for**: Multi-agent supervisor/swarm topologies or A2A cross-agent protocols (route to `multi-agent-orchestration`), standalone RAG indexing/reranking (`ai-rag-retrieval-engineering`), or single-shot text generation with no tool use.

## 2. Veteran Mental Model: Context as Scarce L1 Cache
Thirty years of systems engineering teaches one iron law about agentic apps: **the context window is L1 cache, not main memory**. Every raw 40 KB web scrape, stack trace, or SQL dump stuffed directly into `messages` evicts reasoning capacity, triggers "lost-in-the-middle" instruction amnesia, and compounds per-turn input-token cost quadratically ($O(N^2)$ across $N$ turns).

- **Pointer-over-Payload Rule**: Persist bulky tool outputs to disk or artifact storage and pass a concise summary plus file handle/URI back to the model.
- **Model-as-Untrusted-Caller**: Never let the LLM construct raw SQL, shell strings, or unvalidated URLs. Expose narrow, idempotent, schema-validated tools with server-side tenant authorization.
- **Crash-Safe Checkpointing**: An agent that cannot resume mid-workflow after a 429 rate limit, pod restart, or 4-hour human approval pause is a demo, not infrastructure.

## 3. Production Stack & Implementation Blueprint

### Step 1: Probe Runtime & Checkpointer Dependencies
Verify installed orchestration, validation, and telemetry packages before writing boilerplate:
```powershell
python -c "import importlib.util; mods=['langgraph','pydantic','mcp','opentelemetry']; print({m: bool(importlib.util.find_spec(m)) for m in mods})"
```

### Step 2: Typed State, Idempotent Tool Contracts & Durable Loops
Separate immutable turn logs, monotonic loop counters, and explicit `idempotency_key` fields so retries never double-charge or duplicate external mutations. See [references/durable-execution-and-mcp.md](references/durable-execution-and-mcp.md) for Postgres checkpointer wiring, `interrupt()` HITL gates, and MCP session recovery.

```python
from typing import Annotated, Literal, Sequence, TypedDict
import operator
from pydantic import BaseModel, Field, ValidationError

class AgentState(TypedDict):
    messages: Annotated[Sequence[dict], operator.add]
    step_count: int
    consecutive_errors: int
    pending_approval: bool
    status: Literal["running", "awaiting_human", "completed", "halted"]

class RefundOrderArgs(BaseModel):
    order_id: str = Field(pattern=r"^ORD-[0-9]{6,10}$")
    reason_code: Literal["damaged", "duplicate", "not_received"]
    idempotency_key: str = Field(min_length=16, max_length=64)

def safe_dispatch_tool(raw_args: dict, state: AgentState) -> dict:
    if state["step_count"] >= 12 or state["consecutive_errors"] >= 3:
        return {"status": "halted", "error": "Circuit breaker tripped"}
    try:
        validated = RefundOrderArgs.model_validate(raw_args)
        return {"status": "ok", "args": validated.model_dump()}
    except ValidationError as exc:
        # Return actionable schema errors so the planner self-corrects in <=2 turns
        return {"status": "retry", "error": exc.json(include_url=False)}
```

### Step 3: Context Compaction & Untrusted-Data Sandboxing
Apply sliding-window compaction and structural delimiter isolation documented in [references/context-engineering-and-tool-contracts.md](references/context-engineering-and-tool-contracts.md):
1. Keep the system contract, current plan, and the last 4–6 turns verbatim; summarize older tool observations into a structured `working_memory` block.
2. Wrap all external tool/web/document strings in explicit untrusted-data tags and strip or neutralize control-like prefixes before re-injecting into context.
3. Require an explicit HITL pause (`interrupt`) before irreversible writes (payments, deletes, external emails, production deploys).

## 4. Failure-Mode Matrix & War Stories

| Failure Mode | Production Symptom | Root Cause | Hard Mitigation |
| :--- | :--- | :--- | :--- |
| **Retry Storm on Bad Schema** | 30 turns burned in 20s; API bill spike | Returning generic `"Error 400"` with no loop cap | Return exact Pydantic `ValidationError` diff; trip circuit breaker at `consecutive_errors >= 3` |
| **Duplicate Side Effects** | Customer refunded 3x on transient timeout | Tool lacks idempotency token; LangGraph replays node | Mandatory `idempotency_key` per logical action stored in transactional DB |
| **Indirect Prompt Injection** | Agent exfiltrates DB rows via Slack/HTTP tool | Untrusted webpage/ticket text treated as instructions | Least-privilege tool allowlists, egress proxy deny-list, HITL gate on external sinks |
| **Stale MCP Handle on Resume** | Crash 2 hours after HITL approval | Durable checkpointer resumes with dead stdio/SSE MCP handle | Re-hydrate MCP client sessions per node/turn instead of serializing sockets |
| **Context Rot** | Accuracy collapses after turn 15 | Full JSON tool dumps appended unboundedly | Spill payloads >2 KB to artifact store; inject 5-line digest + path |

## 5. Verification Gates & 2026+ Observability
- **Schema & Circuit-Breaker Tests**: Run `pytest tests/test_agent_contracts.py -v` asserting 100% rejection of malformed arguments and clean halt at `max_steps` / `consecutive_errors`.
- **OpenTelemetry GenAI Tracing (2026 Standard)**: Instrument spans using `gen_ai.operation.name` (`invoke_agent`, `execute_tool`), `gen_ai.usage.input_tokens`, `gen_ai.usage.cache_read.input_tokens`, and `gen_ai.agent.name`—never log unredacted PII in default span attributes (use opt-in sanitized events).
- **Trajectory Eval Gate**: Benchmark end-to-end task success, tool-call precision, and median tokens-per-solved-task across >=25 deterministic mock trajectories before shipping prompt or schema edits.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me` (Pre-Build Interrogation)**: Ask one question at a time with a recommended default before writing agent code: (1) *Which tool calls mutate external state and require an idempotency key + HITL pause?* (2) *What is the hard `max_steps` and per-run USD/token ceiling?* (3) *Which tool outputs come from untrusted external users/URLs and need egress isolation?*
- **`/boost` (Deep Reasoning Escalation)**: Invoke `/boost` when diagnosing non-deterministic tool-selection loops across >8 tools, designing cyclic state graphs with rollback compensation (saga pattern), or resolving subtle prompt-caching prefix invalidation.
- **`/learn` (Post-Incident Capture)**: Whenever an agent hits a novel tool-schema confusion, indirect injection bypass, or MCP timeout in production, extract the exact broken payload and regression test rule into persistent project rules or `learning_proposal.md`.
- **`/automatic-choose-skills` Handoffs**:
  - Escalating to parallel/supervisor agents or A2A handoffs -> `multi-agent-orchestration`
  - Building adversarial evals, red-teaming, or OWASP LLM03 defenses -> `ai-evaluation-safety`
  - Authoring custom MCP servers/transports -> `mcp-server-developer`
  - Wiring vector/BM25 document retrieval tools -> `ai-rag-retrieval-engineering`
  - Hardening auth, RLS, rate limits, and spend caps -> `ai-production`
