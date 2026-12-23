# Durable State Graphs, Budget Guards & Replay Testing

Multi-agent graphs fail in distributed ways: partial worker crashes, zombie tasks, silent schema mismatches, and quadratic cost blowups.

## 1. Durable Checkpointing & Idempotent Reducers
- **Use Explicit State Reducers**: In LangGraph `TypedDict`, attach pure reducers (`operator.add` or bounded `merge_artifacts_by_id`) rather than mutating lists in place, so parallel fan-out branches (`Send(...)`) merge deterministically without race conditions.
- **Deduplicate Retried Artifacts**: Key blackboard entries by `(node_name, step_id, artifact_id)` so replaying a crashed checkpoint node overwrites rather than appending duplicate entries.
- **Persist Checkpoints Externally**: Back multi-step workflows with `AsyncPostgresSaver` keyed by `thread_id`; pass `recursion_limit` at `.invoke(..., config={"recursion_limit": 25})` as a secondary runtime safety net beneath your explicit `MAX_HOPS` state edge.

## 2. Three-Tier Budget & Deadlock Guards
1. **Hop Guard (`MAX_HOPS`)**: Count every node transition in state and route unconditionally to `FINISH` or `ESCALATE` on breach.
2. **Token & Dollar Ledger (`tokens_spent`, `usd_spent`)**: Accumulate `gen_ai.usage.input_tokens` + `output_tokens` across *all* child nodes into shared state; refuse new LLM calls once the workflow ceiling is reached.
3. **Wall-Clock Lease & Worker Timeout**: Wrap every subagent/A2A call in a hard timeout (`asyncio.wait_for(..., timeout=45.0)`). On timeout, transition the branch to `"timed_out"` with structured diagnostic context so the supervisor can fall back or escalate instead of hanging indefinitely.

## 3. Fault-Injection & Replay Verification
Before deploying any multi-agent topology:
- **Cycle Stress Test**: Mock the reviewer node to always return `"REJECT"` and assert the graph exits cleanly at `ESCALATE` within `<= MAX_HOPS` steps.
- **Worker Crash-Resume Test**: Kill/raise an exception inside node #3, re-invoke with the same `thread_id`, and assert nodes #1–#2 are *not* re-executed and external side-effect counts remain `1`.
- **Distributed Trace Audit**: Verify OpenTelemetry `invoke_agent` parent-child links capture total system tokens (`sum(child_tokens)`) accurately so per-task unit economics include *all* orchestrator overhead.
