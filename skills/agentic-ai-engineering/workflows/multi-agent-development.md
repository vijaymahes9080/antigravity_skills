# Multi-Agent Development Workflow

1. **Justify Multi-Agent Overhead**: Prove why a single agent fails (context pollution, parallel speedup, or privilege isolation). If unjustified, stay `SINGLE` or `WORKFLOW`.
2. **Define Disjoint Roles & Ownership**: Assign each specialist explicit `owned_paths`, narrow tool allowlists, and `required_output` schema.
3. **Define Inter-Agent Contracts**: Use typed message envelopes (`agent_id`, `task_id`, `parent_goal_id`, `input_refs`, `status`, `evidence_refs`, `error`, `verification_status`).
4. **Choose Coordination Topology**: Default to **Supervisor-Worker** or **Sequential Pipeline** before trying peer-to-peer, debate, or distributed A2A.
5. **Implement Deduplication & Budgets**: Cap total fan-out, recursion depth, token spend, and retries per subtask.
6. **Add Independent Verification**: Run deterministic tests and fresh-context critique on consolidated output (see [examples/multi-agent/supervisor.py](../examples/multi-agent/supervisor.py)).
7. **Compare Against Single-Agent Baseline**: Record actual quality, latency, and cost delta.
