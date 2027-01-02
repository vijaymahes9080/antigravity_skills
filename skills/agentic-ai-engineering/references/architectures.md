# Core Agentic AI Architectures

Select architectures based on **measurable task requirements** (determinism, parallelism, latency, risk, memory, failure cost), never hype or complexity.

## 1. Single-Agent Architectures

| Architecture | Core Loop | Best Fit | Avoid When |
| :--- | :--- | :--- | :--- |
| **Reactive** | Event/input → action | Simple alerts, routing, triggers | Multi-step reasoning needed |
| **Reasoning** | Structured analysis → answer | Architecture review, math, synthesis | External live state required |
| **Planning** | Plan steps → execute sequentially | Clear multi-step specs | Highly dynamic unknown environments |
| **Tool-Using** | Model selects typed tool → observes | APIs, DB queries, shell/code actions | Unconstrained/high-risk tool access |
| **ReAct** | Thought/action/observation cycle | Interactive search & debugging | Strict deterministic SLA required |
| **Reflection** | Draft → critique against criteria → revise | Writing, code/schema refinement | Objective verifier already exists |
| **Knowledge-Based** | Retrieve → ground → cite → answer | Enterprise docs, policy QA | No maintained corpus |
| **Goal-Driven** | Track goal contract → adapt until exit | Bounded autonomous engineering | Open-ended undefined goals |
| **Stateful** | Persist checkpointed state across turns | Approvals, long jobs, resumes | One-shot stateless transforms |
| **Event-Driven** | Subscribe to events → emit typed actions | Webhooks, queues, monitoring | Tight synchronous chat |
| **Multimodal** | Vision/audio/text inputs → unified action | UI debugging, docs, robotics | Text-only suffices |

## 2. Multi-Agent Architectures

- **Supervisor-Worker**: One coordinator decomposes, delegates, tracks dependencies, and consolidates results. Best default when multiple specialists are genuinely needed.
- **Hierarchical**: Multi-tier managers for large org-scale DAGs (use sparingly; watch latency/cost compounding).
- **Manager-Specialist**: Dynamic specialist invocation with strict context handoffs and tool scoping.
- **Peer-to-Peer**: Agents negotiate directly without a single bottleneck (requires termination/consensus rules).
- **Sequential Pipeline**: Stage A → Stage B → Stage C with typed contracts between stages.
- **Parallel Execution**: Independent slices fanned out concurrently, then aggregated deterministically.
- **Swarm / Handoff**: Agents pass conversation control directly to a better-suited specialist.
- **Blackboard / Shared-State**: Agents read/write typed slots on a shared structured board with ownership locks.
- **Debate / Consensus**: Multiple independent viewpoints scored by a verifier/arbiter (high token cost; reserve for high-stakes trade-offs).
- **Mixture-of-Agents (MoA)**: Diverse proposers → aggregator model (benchmark cost vs. single strong model first).
- **Distributed**: Cross-process / cross-language services communicating via A2A/queues.
- **Dynamic Teams**: Specialists created only when discovered task complexity warrants them.

## 3. Advanced & Hybrid Architectures

- **Plan-and-Execute** / **Planner-Executor-Verifier**: Separate planning from execution and independent verification.
- **Generator-Critic-Refiner**: Decouple creation from critique with concrete rubric checks.
- **Tree / Graph Planning**: Branch multiple candidate paths, prune with deterministic evaluators.
- **Neuro-Symbolic / Deterministic-Probabilistic Hybrid**: Use deterministic code for math, validation, routing, and policy enforcement; reserve LLMs for ambiguity, synthesis, and planning.
- **Knowledge-Graph Agents**: Multi-hop reasoning over structured entities + relations.
- **Model-Agnostic Architecture**: Abstract model calls behind typed provider adapters + capability flags.
