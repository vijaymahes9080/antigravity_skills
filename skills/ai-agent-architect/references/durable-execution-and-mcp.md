# Durable Execution, Checkpointers & MCP Recovery

Production agents run across unreliable networks, LLM 429/503 retries, and human approval delays that span minutes to days. Durable execution guarantees that a workflow resumes from its last committed state without duplicating side effects.

## 1. Checkpointer Architecture (LangGraph / Workflow Runtimes)
- **Never use `MemorySaver` in production**: Process restarts wipe active threads. Persist checkpoints to PostgreSQL (`AsyncPostgresSaver`) keyed by a deterministic `thread_id` (e.g., `tenant_id:ticket_id:run_id`).
- **Node Atomicity Rule**: Keep each graph node focused on *either* one LLM planning call *or* one external side effect—never mix two non-idempotent API calls in the same node, because checkpoint replay re-executes the entire failed node from its top.
- **State Size Discipline**: Store binary blobs, full browser DOMs, and large RAG chunks in object storage/local scratch paths, keeping only compact URIs and structured state inside Postgres checkpoint rows so serialization stays <10 ms.

## 2. Human-in-the-Loop (HITL) Interrupt Pattern
Use explicit interrupt boundaries before irreversible actions (refunds, schema migrations, external messages):
```python
from langgraph.types import interrupt, Command

def execute_sensitive_action(state: dict) -> dict:
    # Pause execution and serialize exact action preview for reviewer
    decision = interrupt({
        "action": state["proposed_tool"],
        "args": state["proposed_args"],
        "risk_tier": "high",
    })
    if not decision.get("approved"):
        return {"status": "rejected", "feedback": decision.get("reason", "Denied by operator")}
    # Proceed using state["idempotency_key"]
    return {"status": "executed"}
```
When resuming hours later via `Command(resume={"approved": True})`, verify that the underlying resource version (`etag` / `updated_at`) has not drifted since the interrupt was raised.

## 3. Stateless MCP Session Recovery Across Pauses
Model Context Protocol (MCP) connections (`stdio` subprocesses or Streamable HTTP sessions) do not survive pod restarts or durable sleep intervals:
- **Re-Hydration Boundary**: Wrap MCP client initialization inside an async context manager scoped to the *tool-execution step* (or lazy reconnect pool keyed by `(server_url, auth_scope)`), never inside serialized `AgentState`.
- **Tool Catalog Versioning**: Hash the MCP `list_tools` JSON schemas at run start; if an MCP server upgrades mid-flight and changes required parameters, fail closed or re-plan rather than firing stale arguments.
- **Per-Tool Timeouts**: Enforce strict `asyncio.wait_for(..., timeout=15.0)` around every MCP `call_tool` invocation so a hung downstream server cannot pin worker slots indefinitely.

## 4. OpenTelemetry GenAI Instrumentation
Align agent traces with `open-telemetry/semantic-conventions-genai`:
- **Root Span**: `invoke_agent` with `gen_ai.agent.name`, `gen_ai.agent.invocation.root=true`, and thread/session correlation ID.
- **Child LLM Spans**: `chat` with `gen_ai.provider.name`, `gen_ai.request.model`, `gen_ai.usage.input_tokens`, `gen_ai.usage.output_tokens`, and `gen_ai.usage.cache_read.input_tokens` (crucial to audit prompt-cache hit rates).
- **Child Tool Spans**: `execute_tool` with tool name, `error.type` on failure, and latency histogram—redact raw user PII before emitting `gen_ai.content.*` events.
