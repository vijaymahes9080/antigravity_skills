# Unified AI Engineering — Pro-Max

A modular, adaptive, evidence-driven Antigravity skill (`unified-ai-engineering`) that unifies **Goal**, **Context**, **Prompt**, **Harness**, and **Loop Engineering** into a single verifiable architecture.

## Directory Structure

```text
unified-ai-engineering/
├── SKILL.md                          # Core operational runbook & progressive disclosure hub
├── README.md                         # Overview, installation, usage, limitations
├── CHANGELOG.md                      # Version history
├── references/
│   ├── research.md                   # Authoritative primary sources & evidence taxonomy
│   ├── prompt-engineering.md         # Instruction design, adaptation & regression testing
│   ├── context-engineering.md        # Write/Select/Compress/Isolate & provenance
│   ├── harness-engineering.md        # Runtime, tools, MCP, isolation, budgets & rollback
│   ├── loop-engineering.md           # Bounded self-correction & termination rules
│   ├── goal-engineering.md           # Goal contracts, conflicts, multi-objective trade-offs
│   ├── architecture.md               # Unified module contracts & meta-engineering
│   └── security.md                   # OWASP LLM Top 10 (2025), MCP security & HITL gates
├── workflows/
│   ├── task-router.md                # 8-mode adaptive intelligence router
│   ├── research-workflow.md          # Hypothesis-driven, citation-grounded research
│   ├── execution-workflow.md         # Harness-bounded execution & checkpointing
│   └── verification-workflow.md      # Independent evaluation & 5-tier comparison
├── templates/
│   ├── prompt-template.md            # Adaptive prompt composition template
│   ├── context-contract.json         # Context packet & trust-boundary schema
│   ├── goal-contract.json            # Structured goal contract schema
│   ├── execution-plan.json           # Harness execution plan & budget schema
│   └── evaluation-report.json        # Evidence-backed evaluation report template
├── scripts/
│   ├── validate_skill.py             # Zero-dependency skill integrity & link validator
│   └── evaluate.py                   # Deterministic rubric & contract evaluator
└── tests/
    ├── test_cases.json               # Unit, integration, regression & adversarial fixtures
    └── test_skill.py                 # Automated unittest suite
```

## Installation & Activation

1. **Global Antigravity install** (already active if placed in `~/.gemini/config/skills/unified-ai-engineering/`).
2. **Project-level install**: copy this folder into `<repo>/.agents/skills/unified-ai-engineering/`.
3. **Activation**: Antigravity automatically discovers `SKILL.md` via its frontmatter `name` and `description`, or invoke it explicitly by naming `unified-ai-engineering`.

## Verification

Run from inside `unified-ai-engineering/`:

```powershell
python scripts/validate_skill.py
python scripts/evaluate.py --input templates/evaluation-report.json
python -m unittest discover -s tests -v
```

Requires Python 3.12+ standard library only (zero external packages).

## Usage Examples

- **Simple task (`FAST`)**: "Explain the difference between `asyncio.gather` and `asyncio.TaskGroup`." → Answers directly without goal/harness scaffolding.
- **Complex architecture (`DEEP` + `VERIFIED`)**: "Design a multi-tenant RAG service with pre-filter ACLs and zero cross-tenant leakage." → Compiles goal contract, applies trust-tagged context design, proposes minimal harness, defines negative security tests.
- **Multi-step implementation (`AGENTIC` + `VERIFIED`)**: "Refactor this FastAPI auth module and verify all tests pass." → Probes repo first, bounds loop retries, runs deterministic tests, reports verified diffs.
- **Research (`RESEARCH`)**: "Compare Streamable HTTP vs legacy SSE in MCP." → Verifies primary spec sources, separates established facts from hypotheses, cites URLs.

## Known Limitations

- Deterministic scripts (`validate_skill.py`, `evaluate.py`) verify structural integrity, contract compliance, security invariants, and link resolution — they do **not** run live LLM inference benchmarks automatically.
- Live model quality comparisons (Basic vs. Prompt vs. Prompt+Context vs. Harness vs. Unified) require an API key/runtime harness and a domain-specific golden dataset.
- Platform-specific tool and permission enforcement depends on the host runtime (e.g., Antigravity hooks, sandbox, or MCP client permissions).

## Future Improvements

- Optional live-eval adapter (`--runner`) for plugging in OpenAI/Gemini/Anthropic/local Ollama APIs to benchmark the 5 comparison tiers on custom golden datasets.
- Automated prompt-template compression estimator calibrated against real tokenizers.
- Integration helper for emitting CI-friendly SARIF/JUnit reports from `validate_skill.py` and `evaluate.py`.
