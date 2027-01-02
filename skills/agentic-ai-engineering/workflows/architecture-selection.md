# Architecture Selection Workflow (13 Modes)

Choose the **simplest architecture** that reliably satisfies the goal, constraints, and risk profile. Document the selection rationale explicitly.

## Decision Ladder (Stop at the First Match)

1. **`DIRECT`**: Can deterministic code/SQL/regex/script solve it cleanly? → Do **not** use an LLM agent.
2. **`SINGLE`**: One LLM call with structured output suffices? → Skip tool loops and multi-agent overhead.
3. **`TOOL`**: Single agent needs 1–N typed tools/APIs/MCP calls? → Use bounded tool-calling loop.
4. **`RAG`**: Needs grounding in private, large, or current corpus? → Add hybrid/contextual retrieval + citations.
5. **`WORKFLOW`**: Known branching, approvals, retries, or multi-step DAG? → Explicit state machine / graph (e.g., LangGraph, MAF, async Python DAG).
6. **`SUPERVISOR`**: Distinct specialist roles or isolated contexts measurably beat one agent? → Add central coordinator + typed handoffs.
7. **`MULTI`**: Parallel independent slices, debate, or peer collaboration needed? → Enforce disjoint ownership + termination rules.
8. **`RESEARCH`**: Hypothesis-driven multi-source investigation? → Claim ledger + primary-source verification.
9. **`AUTONOMOUS`**: Long-running bounded goal inside authorized scope? → Checkpoints + budgets + HITL gates + anti-stall.
10. **`DISTRIBUTED`**: Agents span services/teams/languages? → Use **A2A** Agent Cards + authenticated task endpoints.
11. **`EDGE`**: Offline, private, or tight RAM/VRAM constraint? → Quantized SLM (`llama.cpp`/Ollama/MLX) + narrow tools + local index.
12. **`HYBRID`**: Explicitly combine modes when justified (e.g., `RAG` + `WORKFLOW`, `EDGE` + cloud fallback).
13. **`VERIFIED`**: High-risk, security-critical, or production release? → Always overlay independent deterministic + adversarial verification.

## Required Rationale Output
- Selected mode(s) & why simpler modes fall short.
- Expected cost/latency/complexity trade-off.
- Primary failure mode & mitigation.
- Evaluation baseline to compare against.
