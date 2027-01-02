# Orchestration, State Machines & Model-Agnostic Routing

## 1. Controlled Autonomous Execution Cycle

```text
Understand → Define Goal → Gather Context → Plan → Select Architecture/Agent
  → Execute → Observe → Evaluate → Correct → Verify → Complete
```

Every workflow contract ([templates/workflow-contract.json](../templates/workflow-contract.json)) must declare:
- Objective & scope boundaries
- Allowed tools & permission scopes
- Execution budget (tokens, tool calls, cost)
- Maximum iterations & timeout
- Success criteria & failure conditions
- Human approval gates
- Explicit termination conditions

## 2. Orchestration Topologies

- **State Machines / DAGs**: Best for deterministic branching, retries, conditional gates, and auditability.
- **Event-Driven Queues**: Best for async webhooks, background workers, and bursty workloads (enforce **idempotency keys** and dead-letter queues).
- **Checkpointing & Pause/Resume**: Snapshot typed workflow state before irreversible mutations or HITL pauses so runs resume cleanly after restarts.
- **Safe Rollback**: Prefer atomic/staged writes, git branches/diffs, and compensating actions on failure.

## 3. Model-Agnostic Intelligence & Routing

Abstract providers (OpenAI, Anthropic, Google Gemini, DeepSeek, Qwen, Mistral, Meta Llama, Groq, Ollama, `llama.cpp`, Hugging Face) behind a unified interface with explicit **capability discovery**:

| Capability Flag | Why Check It |
| :--- | :--- |
| `context_window` | Prevent silent truncation; trigger compaction early |
| `structured_outputs` | Know whether native JSON Schema enforcement exists vs. validator-retry |
| `tool_calling` | Avoid sending tool schemas to models without reliable function calling |
| `reasoning_tier` | Route `DIRECT`/`SINGLE` to fast/cheap models; `DEEP`/`VERIFIED` to strong reasoning models |
| `local_vs_cloud` | Respect privacy, offline constraints, and latency/VRAM budgets |

**Fallback Policy**: Transient HTTP/429 → exponential backoff with jitter → secondary compatible model → graceful degradation / escalation. Never assume capability parity across models; benchmark choices against your actual golden dataset.
