# Prompt Engineering

The prompt compiler converts a **Goal Contract** and curated **Context Packet** into a minimal, unambiguous, constraint-aware instruction set tailored to the task complexity and target model.

## 1. Core Capabilities

1. **Intent Classification**: Distinguish query, transform, design, build, debug, audit, research, and autonomous execution intents.
2. **Dynamic Role & Instruction Generation**: Match role specificity to task domain without bloated persona theater.
3. **Zero-Shot vs. Few-Shot Selection**: Default to zero-shot for clear frontier-model tasks; add 1–3 contrasting few-shot examples only when output formatting, edge cases, or tone ambiguity fail zero-shot checks.
4. **Task Decomposition**: Break complex multi-part tasks into ordered stages with explicit handoff artifacts.
5. **Structured Reasoning Strategies**: Select direct response (`FAST`), structured outline (`STANDARD`), decomposition + trade-off matrix (`DEEP`), or hypothesis-action-observation (`RESEARCH`/`AGENTIC`).
6. **Constraint-Aware Prompting**: Put hard invariants, forbidden actions, and scope boundaries in dedicated, high-salience blocks.
7. **Structured Output Contracts**: Enforce JSON Schema, typed tables, or explicit Markdown headings when downstream code or reviewers consume the output.
8. **Ambiguity Detection**: Surface missing prerequisites or conflicting instructions before mutating state.
9. **Prompt Compression & Prefix Stability**: Place immutable instructions/tools/static docs first (for prompt caching), volatile task inputs at the tail, and eliminate redundant adjectives.
10. **Model-Specific Adaptation**:
    - *Reasoning models*: State goals, invariants, and verification criteria concisely; avoid micromanaging internal reasoning steps.
    - *Fast/instruction models*: Provide explicit step order, concrete output schema, and 1–2 short examples.
    - *Local/smaller models*: Narrow tool lists, tighten output format constraints, and reduce context size aggressively.

## 2. Reasoning & Transparency Rule

Request **useful explanations, evidence, key assumptions, and verification summaries** — never demand hidden/private chain-of-thought.

## 3. Adaptive Sizing Policy

| Task Mode | Prompt Structure | Target Overhead |
| :--- | :--- | :--- |
| `FAST` | Objective + output format | Minimal (1–3 lines) |
| `STANDARD` | Objective + context + constraints + verification check | Concise |
| `DEEP` / `AGENTIC` | Role + goal contract + trusted/untrusted delimiters + tool rules + stop criteria + output contract | Comprehensive |

## 4. Prompt Evaluation & Adversarial Testing

Every reusable production prompt must pass:
- **Regression test cases**: Golden inputs checking instruction adherence, format validity, and factual grounding.
- **Boundary/edge cases**: Missing inputs, oversized inputs, conflicting constraints.
- **Adversarial cases**: Direct override attempts, indirect prompt injection inside retrieved data, fake authority headers, and excessive-agency triggers.
- **Delta measurement**: Track pass rate, token count, and latency whenever editing a prompt; revert regressions.
