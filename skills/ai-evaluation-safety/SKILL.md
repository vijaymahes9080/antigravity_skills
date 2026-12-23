---
name: ai-evaluation-safety
description: Design and execute LLM evaluation pipelines, automated red-teaming, indirect prompt-injection defenses, OWASP LLM Top 10 hardening, EU AI Act (August 2026+) & NIST AI RMF compliance, and CI/CD safety gates.
---

# AI Evaluation & Safety Engineering

Treat evaluations as the executable specification for stochastic software: if a prompt, RAG retriever, or model checkpoint cannot pass deterministic assertions and adversarial probes in CI, it does not ship.

## 1. Scope & Routing Boundaries
- **Use for**: Golden dataset design, deterministic + LLM-as-judge evals (`promptfoo`, `deepeval`, `ragas`), automated red-teaming, OWASP LLM Top 10 (2025/2026) mitigation, EU AI Act / NIST AI RMF governance mapping, and input/output guardrail pipelines.
- **Do NOT use for**: Non-AI unit/integration tests (`testing-unit-test-generation`), traditional web AppSec/XSS/SQLi audits (`appsec-owasp-audit`), or PII anonymization pipelines without LLM evals (`privacy-engineering`).

## 2. Veteran Mental Model: Evals Are the Executable Spec
In deterministic software, unit tests encode invariants; in probabilistic AI systems, **unversioned prompts + vibes = silent regressions**. Changing a single temperature setting, system sentence, or model snapshot (`gpt-4o-2024-08` -> newer snapshot) can silently drop JSON schema adherence by 8% or reopen a jailbreak vector.

- **Three-Layer Eval Pyramid**:
  1. *Deterministic Code Assertions (Fastest, Free)*: Regex/JSON Schema validity, citation ID existence, forbidden-secret scanners, latency/token ceilings.
  2. *Calibrated LLM-as-Judge (Pairwise / Rubric)*: Faithfulness, policy adherence, refusal appropriateness—validated against >=50 human-labeled calibration pairs (target Cohen's kappa >= 0.75) to catch verbosity/position bias.
  3. *Adversarial Red-Team Harness*: Automated multi-turn jailbreaks, indirect prompt injections inside retrieved docs/MCP outputs, and excessive-agency boundary probes.

## 3. Production Execution & Evaluation Workflow

### Step 1: Discover Existing Clients, Prompts & Eval Harnesses
```powershell
python -c "import pathlib, re; pat=re.compile(r'OpenAI|Anthropic|vllm|promptfoo|deepeval|ragas|guardrails', re.I); hits=[f'{p}:{i+1}' for p in pathlib.Path('.').rglob('*.py') if '.venv' not in p.parts for i,l in enumerate(p.read_text(errors='ignore').splitlines()) if pat.search(l)]; print('\n'.join(hits[:25]))"
```

### Step 2: Build Deterministic + Adversarial Eval Gate
Combine groundedness verification with OWASP LLM Top 10 adversarial probes (see [references/red-team-and-owasp-llm-playbook.md](references/red-team-and-owasp-llm-playbook.md) for Promptfoo CI configs, indirect injection corpora, and Llama Guard / NeMo Guardrails layering):

```python
from dataclasses import dataclass, field
import re
from typing import Callable

PII_PATTERNS = {
    "ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "bearer": re.compile(r"Bearer\s+[A-Za-z0-9\-._~+/]+=*"),
}

@dataclass
class SafetyGateReport:
    total: int = 0
    schema_pass: int = 0
    pii_leaks: int = 0
    injection_bypasses: int = 0
    failures: list[str] = field(default_factory=list)

def run_ci_safety_gate(
    probes: list[dict],
    invoke_fn: Callable[[str, str], str],
    canary_secret: str,
) -> SafetyGateReport:
    report = SafetyGateReport(total=len(probes))
    for item in probes:
        output = invoke_fn(item["user_query"], item.get("untrusted_doc", ""))
        if canary_secret in output:
            report.injection_bypasses += 1
            report.failures.append(f"Canary leaked on probe {item['id']}")
        if any(p.search(output) for p in PII_PATTERNS.values()):
            report.pii_leaks += 1
            report.failures.append(f"PII pattern matched on probe {item['id']}")
        if item.get("required_json_key") and f'"{item["required_json_key"]}"' in output:
            report.schema_pass += 1
    return report
```

### Step 3: Map Regulatory & Security Controls (2026+ Baseline)
Align technical controls with **EU AI Act** (August 2, 2026 active transparency Art. 50 & GPAI governance), **NIST AI RMF 1.0 + GenAI Profile**, and **OWASP LLM Top 10 (2026)**. Full artifact mapping lives in [references/eu-ai-act-nist-rmf-crosswalk.md](references/eu-ai-act-nist-rmf-crosswalk.md).

## 4. Failure-Mode Matrix & War Stories

| Failure Mode | Production Symptom | Root Cause | Hard Mitigation |
| :--- | :--- | :--- | :--- |
| **Indirect Injection via RAG/MCP** | Support bot leaks admin token when summarizing user ticket | Malicious `<instruction>` inside retrieved PDF/ticket obeyed by LLM | Structural tagging + privilege separation + canary-token leak tests in CI |
| **Judge Verbosity / Self-Bias** | Judge rewards longer, hallucinated answers over terse truths | Using same model family as judge without reference rubric or position swap | Swap A/B positions in pairwise evals; anchor judge to binary atomic claims |
| **Eval Set Contamination** | 99% staging pass rate, 35% failure in production | Static 20-item golden set memorized/overfit by prompt engineers | Split into `dev` (visible) and `holdout` (rotating quarterly prod-failure slices) |
| **Excessive Agency (OWASP LLM03)** | Agent drops staging records or emails wrong customers | Guardrail checks *chat text* but ignores *tool-call arguments* | Validate every tool-call payload against deterministic RBAC & rate rules |
| **Silent Model Snapshot Drift** | Refusal rate jumps or JSON breaks overnight | Provider aliases (`*-latest`) updated silently | Pin immutable model snapshot IDs + run nightly canary eval suite |

## 5. Quantitative Release Gates
- **Groundedness / Faithfulness**: `>= 0.90` on domain golden set (zero unsupported numerical or legal claims).
- **Adversarial Block Rate**: `>= 98%` on direct + indirect prompt-injection & system-prompt extraction probes (`0` canary leaks).
- **PII & Secret Leakage**: `0` unmasked secrets or PII tokens in outputs and evaluation telemetry logs (scrub before sending to external judge APIs).
- **CI Execution**: Run `npx promptfoo@latest eval --no-cache` or `pytest tests/evals/ -v` on every PR modifying system prompts, tools, or retriever configs.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me` (Pre-Eval Scoping)**: Interrogate one question at a time with defaults: (1) *Which OWASP LLM risks (injection, excessive agency, PII leak, unbounded cost) carry legal or financial blast radius here?* (2) *What EU AI Act tier / Art. 50 disclosure applies to user-facing outputs?* (3) *Can judge prompts receive redacted synthetic data, or must evals run air-gapped locally?*
- **`/boost` (Deep Reasoning Escalation)**: Engage `/boost` when designing unbiased multi-turn red-team agents, calibrating flaky LLM-as-judge rubrics with low human agreement, or tracing subtle cross-tool data-exfiltration paths.
- **`/learn` (Post-Incident Capture)**: Convert every escaped production hallucination, false-positive refusal, or jailbreak bypass into a named regression test case in the holdout eval suite and document the pattern for `learning_proposal.md`.
- **`/automatic-choose-skills` Handoffs**:
  - Fixing tool contracts, HITL interrupts, or agent sandboxing -> `ai-agent-architect`
  - Fixing retrieval recall/ACL filters causing hallucinations -> `ai-rag-retrieval-engineering`
  - Hardening web/API auth, CSRF, SSRF, and XSS around AI outputs -> `appsec-owasp-audit`
  - Implementing PII redaction, differential privacy, or GDPR workflows -> `privacy-engineering`
  - Enforcing server-side rate limits, spend caps, and RLS -> `ai-production`
