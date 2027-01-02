# Single-Agent Development Workflow

1. **Define Goal & Contracts**: Populate [goal-contract.json](../templates/goal-contract.json) and [agent-contract.json](../templates/agent-contract.json).
2. **Design Minimal Tools**: Define typed inputs/outputs and allowlists in [tool-contract.json](../templates/tool-contract.json). Keep tool count small and focused.
3. **Curate Context**: Prepare [context-contract.json](../templates/context-contract.json) with provenance, freshness, secret redaction, and `<untrusted_data>` delimiters.
4. **Choose Model & Runtime**: Verify actual provider capabilities (`context_window`, `tool_calling`, `structured_outputs`).
5. **Implement Bounded Loop**: Enforce `max_iterations`, `timeout_seconds`, retry backoff, and classified error handling (see [examples/single-agent/agent.py](../examples/single-agent/agent.py)).
6. **Add Deterministic Checks & Tests**: Unit-test tool schemas, permission blocks, loop termination, and adversarial inputs before adding live LLM calls.
7. **Benchmark vs. `DIRECT` / `SINGLE`**: Measure pass rate, latency, and token cost against a simpler baseline.
