# Research Grounding & Evidence Taxonomy

This reference grounds `unified-ai-engineering` in authoritative primary documentation, peer-reviewed papers, and security standards. It strictly separates **established production practices** from **evolving/experimental hypotheses**.

## 1. Established Primary Sources

### Agent & Context Engineering
- **Anthropic — *Building Effective Agents***: Distinguishes deterministic *workflows* (predefined code paths) from *agents* (LLM-directed tool loops). Recommends starting with the simplest pattern that solves the problem before adding multi-agent complexity.
- **Anthropic — *Effective Context Engineering for AI Agents***: Frames context as a finite attention budget vulnerable to *context rot* even on 1M+ token windows. Establishes the four operational pillars: **Write**, **Select**, **Compress**, and **Isolate**. Recommends structured XML/Markdown delimiters, just-in-time retrieval, compaction, subagent isolation, and prompt-caching prefix stability.
- **Anthropic — *Contextual Retrieval* / *Effective Harnesses for Long-Running Agents***: Combines contextualized chunk retrieval with initializer/worker session artifacts so multi-window runs preserve verified state cleanly.
- **OpenAI — *A Practical Guide to Building Agents***: Defines core agent primitives (model, tools, instructions, guardrails, state) and manager-worker orchestration patterns, emphasizing evaluation datasets before complex routing loops and human escalation thresholds.
- **OpenAI — *Harness Engineering***: Frames the model as a capable engine requiring surrounding infrastructure across four pillars: **Information** (`AGENTS.md`, architecture docs), **Constraints** (permissions, blocked commands, typed boundaries), **Verification** (linters, type checks, tests, CI), and **Correction** (error feedback loops, drift cleanup).

### Peer-Reviewed Foundations
- **Yao et al. (2022)**, *"ReAct: Synergizing Reasoning and Acting in Language Models"*, `arXiv:2210.03629` — Interleaving reasoning actions with external tool observations grounds multi-step decisions and reduces hallucination compared to open-loop generation.
- **Shinn et al. (2023)**, *"Reflexion: Language Agents with Verbal Reinforcement Learning"*, `arXiv:2303.11366` — Stores structured verbal failure critiques in episodic memory to improve subsequent bounded retries without modifying model weights.
- **Liu et al. (2023)**, *"Lost in the Middle: How Language Models Use Long Contexts"*, `arXiv:2307.03172` — Demonstrates U-shaped attention recall: critical facts placed at the beginning or end of a long context are retrieved far more reliably than facts buried in the middle.

### Protocols & Security Standards
- **Model Context Protocol (MCP) Specification — Streamable HTTP Transport**: Replaces legacy dual-endpoint HTTP+SSE with single-endpoint Streamable HTTP (POST + optional SSE responses). Security requirements include strict `Origin` validation, cryptographic `Mcp-Session-Id` handling, TLS in production (`127.0.0.1` binding locally), and OAuth 2.1 with RFC 8707 Resource Indicators.
- **OWASP Top 10 for Large Language Model Applications (2025)**:
  - `LLM01:2025` Prompt Injection (Direct & Indirect)
  - `LLM02:2025` Sensitive Information Disclosure
  - `LLM03:2025` Supply Chain Vulnerabilities
  - `LLM04:2025` Data and Model Poisoning
  - `LLM05:2025` Improper Output Handling
  - `LLM06:2025` Excessive Agency
  - `LLM07:2025` System Prompt Leakage
  - `LLM08:2025` Vector and Embedding Weaknesses
  - `LLM09:2025` Misinformation
  - `LLM10:2025` Unbounded Consumption

## 2. Established vs. Experimental Matrix

| Technique | Status | Operational Guidance |
| :--- | :--- | :--- |
| Deterministic workflows before dynamic agents | **Established** | Default to workflows unless dynamic routing is demonstrably needed |
| Context curation (Write/Select/Compress/Isolate) | **Established** | Apply for all multi-turn or repository-scale tasks |
| Placing critical instructions at context edges | **Established** | Mitigates U-shaped middle-context recall degradation |
| Prompt caching via immutable prefixes | **Established** | Lock system prompt/tools/static docs first; keep volatile turns at tail |
| Typed tool schemas + least-privilege permissions | **Established** | Mandatory for `AGENTIC`, `AUTONOMOUS`, and `VERIFIED` modes |
| Bounded ReAct / test-driven verification loops | **Established** | Always pair with objective exit criteria and retry caps |
| Episodic verbal reflection (`Reflexion`-style) | **Moderate** | Effective when grounded in deterministic errors (test/lint logs), weaker on subjective tasks |
| Large autonomous multi-agent swarms | **Experimental / High Variance** | Often adds coordination cost and failure modes; use only with disjoint ownership and measured ROI |
| Self-modifying prompts without offline regression gates | **Experimental / Risky** | Propose changes only; require human review, versioning, and benchmark gating |

## 3. Research Integrity Rules

1. Never fabricate citations, DOIs, arXiv IDs, URLs, or benchmark scores.
2. Separate verified source claims from engineering inference and hypotheses.
3. Prefer current official docs and primary papers over secondary summaries.
4. When a fact is unverified or time-sensitive, mark it explicitly as `UNVERIFIED` or `HYPOTHESIS`.
