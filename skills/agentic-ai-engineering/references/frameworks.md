# Agent Frameworks & Ecosystem Comparison

Framework choices must follow architectural requirements (state durability, typing, multi-agent coordination, protocol support, ops footprint). Always verify current package versions, APIs, and licenses against official documentation before pinning.

## 1. Core Framework Matrix

| Framework | Core Paradigm | Strengths | Limitations / Watchouts | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **LangGraph** (+ LangChain / LangSmith) | Explicit stateful graphs (nodes, edges, checkpoints) | Durable execution, pause/resume HITL, rich observability | Steeper upfront graph design | Production stateful workflows, complex branching & loops |
| **PydanticAI** | Type-safe, code-first Python agents | Native Pydantic validation, DI, clean DX, validation retry loop | Smaller multi-agent orchestration surface | Robust single-agent / typed-output Python services |
| **Microsoft Agent Framework (MAF)** | Unified AutoGen + Semantic Kernel (`agent-framework` / `.NET`) | Converges multi-agent conversations with enterprise DI, middleware, OTel, MCP, Azure Foundry | Newer unified API surface — verify migration docs | Enterprise Python/.NET teams needing Azure/M365 + workflows |
| **OpenAI Agents SDK** | Lightweight primitives + native handoffs & tracing | Minimal boilerplate, clean handoffs, built-in guardrails | Optimized primarily for OpenAI ecosystem | OpenAI-centric apps needing fast multi-agent handoffs |
| **Google ADK** | Multi-language agent SDK with native A2A | First-class `RemoteA2aAgent` & A2A server exposure, multi-language | Verify provider adapter needs for non-Google stacks | Distributed cross-language multi-agent systems |
| **CrewAI** | Role-based multi-agent crews + Flows | Fast prototyping of team personas & business workflows | Autonomous loops can be harder to debug deterministically | Rapid prototypes, content/research team workflows |
| **Smolagents** (Hugging Face) | Code-centric agents (Python execution) | Tiny footprint, efficient multi-step computation | **Requires strict sandboxing** for generated code | Math, data analysis, sandboxed tool scripting |
| **DSPy** | Declarative programmatic prompt optimization | Compiles signatures & few-shot demos against metrics | Paradigm shift; not a full durable workflow runtime | Systematic prompt/RAG pipeline optimization |
| **LlamaIndex** | Data/retrieval-centric agent workflows | Deep document ingestion, indexing, Agentic RAG primitives | Less focused on general enterprise orchestration | Document-heavy RAG & knowledge agents |
| **Haystack** | Modular composable NLP/RAG pipelines | Explicit component pipelines, strong retrieval ecosystem | Extra wiring for open-ended autonomous loops | Modular enterprise search & RAG pipelines |
| **Plain Async Python / Custom Harness** | Minimal typed loop + `httpx` / SDK | Zero bloat, total control, trivial testing & debugging | You own checkpointing, retries, and tracing | Lean single/tool agents where frameworks add drag |

## 2. Selection Rule of Thumb

1. **Need zero bloat and simple tool loop?** → Custom typed Python harness or **PydanticAI**.
2. **Need durable state, branching, HITL pause/resume?** → **LangGraph** or **Microsoft Agent Framework**.
3. **Need cross-service / cross-language remote agents?** → **Google ADK** + **A2A** (or any A2A-compliant server/client).
4. **Need programmatic prompt/RAG optimization?** → **DSPy** paired with your runtime.
5. **Need code-execution math/data agents?** → **Smolagents** inside an isolated container/sandbox.
6. **Avoid lock-in:** Keep core business logic, tool contracts, and prompts independent of framework-specific wrappers.
