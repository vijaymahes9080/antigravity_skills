# Agentic AI Engineering — Pro-Max

An architecture-first, framework-independent, reusable Antigravity skill (`agentic-ai-engineering`) for designing, implementing, debugging, evaluating, and deploying production Agentic AI systems.

## Directory Structure

```text
agentic-ai-engineering/
├── SKILL.md
├── README.md
├── CHANGELOG.md
├── references/
│   ├── research.md
│   ├── architectures.md
│   ├── design-patterns.md
│   ├── frameworks.md
│   ├── multi-agent-systems.md
│   ├── orchestration.md
│   ├── mcp.md
│   ├── agentic-rag.md
│   ├── memory.md
│   ├── local-edge-ai.md
│   ├── evaluation.md
│   └── security.md
├── workflows/
│   ├── architecture-selection.md
│   ├── agent-development.md
│   ├── multi-agent-development.md
│   ├── research-innovation.md
│   ├── debugging-optimization.md
│   └── production-deployment.md
├── templates/
│   ├── agent-contract.json
│   ├── goal-contract.json
│   ├── tool-contract.json
│   ├── context-contract.json
│   ├── workflow-contract.json
│   └── evaluation-report.json
├── scripts/
│   ├── validate_skill.py
│   └── evaluate_skill.py
├── examples/
│   ├── single-agent/agent.py
│   ├── multi-agent/supervisor.py
│   ├── agentic-rag/rag_pipeline.py
│   └── mcp-agent/mcp_client_contract.py
└── tests/
    ├── test_cases.json
    └── test_skill.py
```

## Installation & Activation

1. **Global Antigravity install**: place under `~/.gemini/config/skills/agentic-ai-engineering/`.
2. **Project-level install**: copy into `<repo>/.agents/skills/agentic-ai-engineering/`.
3. **Activation**: auto-discovered via `SKILL.md` frontmatter, or invoke directly by naming `agentic-ai-engineering`.

## Verification & Runnable Examples

Requires Python 3.12+ standard library only (zero third-party packages):

```powershell
python scripts/validate_skill.py
python scripts/evaluate_skill.py --input templates/evaluation-report.json
python examples/single-agent/agent.py
python examples/multi-agent/supervisor.py
python examples/agentic-rag/rag_pipeline.py
python examples/mcp-agent/mcp_client_contract.py
python -m unittest discover -s tests -v
```

## Known Limitations

- The included Python examples use deterministic mock/local adapters so they run offline with zero API keys or external installs; they demonstrate **contracts, control flow, trust boundaries, and termination rules**, not live LLM inference quality.
- Framework comparison notes reflect verified ecosystem state at authoring time; always verify exact package versions and API signatures against official docs before pinning dependencies.
- Hardware/VRAM sizing and live multi-agent ROI must be benchmarked on your actual target hardware and golden dataset.
