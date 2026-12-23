# EU AI Act (August 2026+) & NIST AI RMF Engineering Crosswalk

Translate regulatory obligations into verifiable repository artifacts rather than vague policy PDFs.

## 1. EU AI Act Key Milestones (Post-Omnibus / August 2026 Enforcement)
- **August 2, 2026 Active Obligations**:
  - **Article 50 Transparency**: User-facing chatbots must clearly disclose AI interaction; synthetic audio, images, video, and manipulated text must carry machine-readable provenance/watermark metadata (e.g., C2PA / standardized metadata flags) and visible disclosure where applicable.
  - **GPAI Provider Governance**: Technical documentation, copyright-compliance policy, and training-data summaries enforced by the EU AI Office.
  - **Systemic-Risk GPAI**: Mandatory adversarial red-teaming, cybersecurity hardening, and serious-incident reporting pipelines.
- **High-Risk Systems (Annex III / Annex I)**: Maintain risk-management logs, dataset lineage, human-oversight controls, and accuracy/robustness/cybersecurity test evidence ahead of staged 2027–2028 enforcement dates.

## 2. NIST AI RMF 1.0 + GenAI Profile -> Concrete Repo Artifacts

| NIST Function | Engineering Question | Required Repo / Ops Artifact |
| :--- | :--- | :--- |
| **Govern** | Who owns kill-switches, model upgrades, and incident escalation? | `MODEL_CARD.md` with named owner, risk tier, rollback runbook, and vendor DPA status |
| **Map** | What data, third-party models, and downstream tools are touched? | Architecture diagram + data-flow inventory separating PII, public, and tenant-scoped corpora |
| **Measure** | How do we prove safety, bias, and accuracy quantitatively? | Versioned CI eval suite (`promptfoo`/`deepeval`), disaggregated subgroup bias metrics, red-team pass ledger |
| **Manage** | What happens when a live model drifts or is attacked? | Automated feature-flag kill switch, fallback deterministic response, 24h incident-triage log |

## 3. Minimal Production `MODEL_CARD.md` & Telemetry Checklist
- **Model Pinning**: Record exact base model digest/snapshot, quantization format, and guardrail model version.
- **Telemetry Privacy**: Hash user IDs and scrub PII *before* writing evaluation logs or shipping traces to third-party observability/judge SaaS tools.
- **Kill-Switch Test**: Verify quarterly in staging that flipping `AI_FEATURE_ENABLED=false` or `AI_AUTONOMOUS_TOOLS_ENABLED=false` degrades cleanly to human queue or deterministic search within 30 seconds.
