# Unified Intelligence Architecture & Meta-Engineering

## 1. Inter-Module Contracts

Each module communicates through explicit, inspectable artifacts rather than implicit prose:

| Stage | Module | Input | Output Artifact | Deterministic? |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Goal Compiler** | Raw user request | `goal-contract.json` | Hybrid (schema validated deterministically) |
| 2 | **Adaptive Router** | Goal contract + runtime probes | Mode selection + budget | Rules-first + LLM tie-break |
| 3 | **Context Manager** | Goal + workspace/docs/memory | `context-contract.json` | Mostly deterministic (filters, dedupe, tags) |
| 4 | **Prompt Compiler** | Goal + Context + Mode | Structured prompt (`prompt-template.md`) | Template-driven |
| 5 | **Execution Harness** | Prompt + Plan + Runtime | `execution-plan.json` + tool runtime | Deterministic enforcement |
| 6 | **Loop Controller** | Actions + Observations | Iteration state + checkpoints | Deterministic stop rules |
| 7 | **Independent Evaluator** | Deliverable + Acceptance criteria | `evaluation-report.json` | Deterministic tests first, LLM judge second |

## 2. Minimum Sufficient Architecture Principle

- Prefer **deterministic code** over LLM calls for validation, parsing, schema checks, sorting, deduplication, and link checks.
- Prefer **single-agent workflows** over multi-agent orchestration unless parallel slices have disjoint ownership and measurable latency/quality gain.
- Prefer **concise operational prompts** over multi-page roleplay.
- Avoid speculative abstractions, unused plugins, and empty scaffolding.

## 3. Meta-Engineering & Continuous Improvement

Improve `unified-ai-engineering` through an evidence-driven, version-controlled cycle:

1. **Instrument**: Log failure signatures, rework counts, context bloat, and validation outcomes.
2. **Classify Failure Patterns**: Prompt ambiguity, missing/stale context, tool mismatch, loop stall, goal drift, or security boundary gap.
3. **Propose Minimal Change**: Edit one owning reference, template, or script — do not duplicate rules across files.
4. **Gate with Offline Verification**: Run `validate_skill.py`, `evaluate.py`, and `unittest` suite; compare against baseline on regression + adversarial fixtures.
5. **Version & Authorize**: Update `CHANGELOG.md` (SemVer), obtain human review/approval, and never silently self-modify persistent safety rules, permission boundaries, or model weights.

## 4. Five-Tier Benchmark Ladder

When evaluating architectural upgrades on a real golden dataset, compare honestly across:
1. `T1`: Basic prompting
2. `T2`: Prompt engineering only
3. `T3`: Prompt + Context engineering
4. `T4`: Harness-enabled execution
5. `T5`: Full unified architecture (Goal + Context + Prompt + Harness + Loop + Evaluator)

Always label structural/static script checks separately from live-LLM benchmark metrics. Never claim unmeasured gains.
