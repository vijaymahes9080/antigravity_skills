# Agent Design Pattern Library

Concise reference for 17 reusable patterns. Always apply the simplest pattern that solves the bottleneck.

| # | Pattern | Problem Solved | Key Failure Mode / Anti-Pattern | Primary Eval Check |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Router** | Send inputs to right path/model | Brittle keyword matching; misrouting edge cases | Routing accuracy matrix |
| 2 | **Supervisor** | Coordinate heterogeneous specialists | Coordinator loops or re-does worker tasks | Subgoal completion & token overhead |
| 3 | **Orchestrator-Worker** | Decompose dynamic subtasks | Unbounded fan-out or duplicate work | DAG completion & wall-clock speedup |
| 4 | **Prompt Chaining** | Break complex transform into clean steps | Error compounding across stages | Per-stage contract pass rate |
| 5 | **Parallelization** | Cut latency / gather diverse checks | Race conditions / overlapping writes | Conflict rate & p95 latency |
| 6 | **Evaluator-Optimizer** | Iteratively improve against rubric | Weakening rubric or oscillating edits | Score delta vs. iteration cap |
| 7 | **Planner-Executor** | Handle long multi-step goals | Stale plans after environment changes | Plan validity & replan trigger rate |
| 8 | **Reflection** | Self-correct errors with critique | Rationalizing mistakes without new evidence | Error recovery rate |
| 9 | **Human-in-the-Loop (HITL)** | Gate risky/ambiguous actions | Alert fatigue from trivial prompts | Precision of escalation triggers |
| 10 | **Tool Delegation** | Offload computation/IO to tools | Excessive agency / unvalidated args | Tool-call schema & permission pass |
| 11 | **Dynamic Routing** | Adapt model/depth by complexity | Always picking max-cost model | Cost per solved task |
| 12 | **Knowledge Retrieval (RAG)** | Ground answers in private/current docs | Injecting stale/irrelevant chunks | Recall@k, citation accuracy |
| 13 | **Agent Handoff** | Transfer control cleanly between roles | Dumping full raw transcript on handoff | Handoff context size & success rate |
| 14 | **Memory-Augmented** | Reuse verified preferences/episodes | Storing noisy or poisoned turns | Retention precision & staleness rate |
| 15 | **Event-Driven** | React asynchronously to triggers | Duplicate processing without idempotency | Idempotency & dead-letter recovery |
| 16 | **Fault-Tolerant Execution** | Survive transient/tool failures | Blind infinite retries | Recovery rate & max-retry compliance |
| 17 | **Deterministic + AI Hybrid** | Keep invariants 100% reliable | Letting LLM do schema checks or arithmetic | Invariant violation rate (target: 0) |

## Security Note Across All Patterns
- Isolate untrusted data from instructions (`LLM01:2025`).
- Validate typed contracts at every handoff/boundary (`LLM05:2025`).
- Bound concurrency, retries, tokens, and recursion depth (`LLM10:2025`).
- Gate destructive/external writes with explicit allowlists and HITL (`LLM06:2025`).
