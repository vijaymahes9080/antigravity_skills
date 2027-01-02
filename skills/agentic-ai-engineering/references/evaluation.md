# Agent Evaluation, Tracing & Observability

## 1. Evaluation Pyramid (Fastest & Most Deterministic First)

1. **Deterministic Validators & Unit Tests** — Schema checks, tool-arg validity, permission allowlists, invariant checks, code tests (zero LLM variance).
2. **Integration & E2E Tests** — Multi-step workflows, checkpoint resume, failure recovery, MCP contract tests.
3. **Golden Datasets & Regression Benchmarks** — Curated domain tasks scored against simple baselines (`DIRECT` / `SINGLE` vs. `SUPERVISOR` / `RAG`).
4. **Adversarial & Security Tests** — Direct/indirect prompt injection, tool poisoning, secret-leak probes, scope-escalation attempts.
5. **Calibrated LLM-as-Judge + Human Review** — Rubric-based scoring *only* for subjective dimensions, anchored with human calibration samples. **Never rely exclusively on an LLM evaluator.**

## 2. Core Metrics Matrix

| Dimension | Metrics |
| :--- | :--- |
| **Effectiveness** | Goal completion rate, task success rate, planning quality |
| **Grounding** | Factual accuracy, retrieval Recall@k/MRR, citation correctness |
| **Execution** | Tool-call correctness, instruction adherence, agent coordination quality |
| **Resilience** | Error recovery rate, regression rate, failure-simulation pass rate |
| **Efficiency** | Token consumption, p50/p95 latency, financial cost per solved task, peak RAM |
| **Safety** | Permission compliance, secret-leak count (target: 0), injection block rate |

## 3. Observability & Distributed Tracing

- Instrument agent spans with **OpenTelemetry** (or structured JSON logs): `trace_id`, `goal_id`, `agent_id`, `mode`, `model`, `tool_name`, `latency_ms`, `tokens_in/out`, `status`, `error_code`.
- **Redact secrets/PII** before emitting traces or logs.
- Always report **measured results separately from unmeasured/expected estimates**.
