# Research Grounding & Verified Ecosystem Landscape

## 1. Verified Primary Sources & Standards

### Frameworks & Protocols
- **Microsoft Agent Framework (MAF)** — Unified open-source successor converging **AutoGen** (multi-agent conversation, group chat, Magentic-One patterns) and **Semantic Kernel** (enterprise plugins, type safety, DI, middleware, OpenTelemetry, Azure/Foundry integration) across Python (`agent-framework`) and .NET (`Microsoft.Agents.AI`), separating `ChatAgents` from explicit `Workflows`.
- **Agent2Agent (A2A) Protocol (Linux Foundation / Agentic AI Foundation)** — Open vendor-neutral standard originally created by Google for cross-framework, cross-language agent discovery and delegation via **Agent Cards**, JSON-RPC 2.0 over HTTP, and SSE streaming. Pairs cleanly with **MCP** (MCP: agent ↔ tools/data; A2A: agent ↔ agent).
- **Google Agent Development Kit (ADK)** — Open-source framework with native A2A integration (`RemoteA2aAgent`, exposing agents as A2A servers) across multiple languages.
- **Model Context Protocol (MCP)** — Open protocol for tool/resource/prompt discovery over `stdio` or single-endpoint **Streamable HTTP** (with `Origin` validation, `Mcp-Session-Id` integrity, and OAuth 2.1 + RFC 8707 Resource Indicators).
- **Anthropic** — *Building Effective Agents* (workflows vs. agents, simplest-pattern-first), *Effective Context Engineering for AI Agents* (Write, Select, Compress, Isolate; context rot).
- **OpenAI** — *A Practical Guide to Building Agents* (primitives, manager-worker, guardrails, eval-first) and *Harness Engineering* (Information, Constraints, Verification, Correction).

### Peer-Reviewed Papers
- **Yao et al. (2022)**, *ReAct: Synergizing Reasoning and Acting in Language Models* (`arXiv:2210.03629`).
- **Shinn et al. (2023)**, *Reflexion: Language Agents with Verbal Reinforcement Learning* (`arXiv:2303.11366`).
- **Liu et al. (2023)**, *Lost in the Middle: How Language Models Use Long Contexts* (`arXiv:2307.03172`).

### Security Standards
- **OWASP Top 10 for Large Language Model Applications (2025)** (`LLM01:2025` through `LLM10:2025`).

## 2. Established vs. Experimental Matrix

| Area | Status | Guidance |
| :--- | :--- | :--- |
| Explicit state graphs / DAGs with checkpointing | **Established** | Default for production multi-step workflows |
| Typed tool schemas + MCP `stdio` / Streamable HTTP | **Established** | Validate inputs/outputs and treat metadata as untrusted |
| A2A Agent Cards for cross-service delegation | **Emerging Standard** | Strong fit when agents span services, teams, or languages |
| Hybrid retrieval (BM25 + Dense + Rerank) | **Established** | Measure Recall@k, MRR, and faithfulness on golden queries |
| Code-executing agents (e.g., Smolagents-style) | **Moderate / Sandbox-Required** | Powerful for math/data, requires strict container/sandbox isolation |
| Autonomous multi-agent swarms / debate | **Experimental / High Variance** | Often increases token cost and drift; require baseline comparison |
| Self-modifying prompts/topologies without offline evals | **Experimental / Risky** | Always gate persistent changes with regression tests + human review |

## 3. Research Integrity Rule
Never assume framework versions, APIs, licensing details, or benchmark numbers without checking current official documentation. Always label unverified claims as `UNVERIFIED` or `HYPOTHESIS`.
