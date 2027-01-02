# Changelog

All notable changes to `unified-ai-engineering` are documented in this file.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2027-01-02

### Added
- Core `SKILL.md` with progressive disclosure, 8-mode adaptive router, loop termination rules, and security invariants.
- Eight authoritative reference guides under `references/` covering research grounding, prompt engineering, context engineering, harness engineering, loop engineering, goal engineering, unified architecture, and security (OWASP LLM Top 10 2025 + MCP Streamable HTTP).
- Four operational workflows under `workflows/`: `task-router.md`, `research-workflow.md`, `execution-workflow.md`, and `verification-workflow.md`.
- Five reusable templates under `templates/`: `prompt-template.md`, `context-contract.json`, `goal-contract.json`, `execution-plan.json`, and `evaluation-report.json`.
- Zero-dependency Python validation and evaluation scripts: `scripts/validate_skill.py` and `scripts/evaluate.py`.
- Automated test suite (`tests/test_skill.py`) and structured test fixtures (`tests/test_cases.json`) covering unit, integration, regression, and adversarial cases.
- Registered in `automatic-choose-skills` routing matrix (79 skills).
