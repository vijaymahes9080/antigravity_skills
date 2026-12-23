---
name: explainable-ai-xai
description: Explainable AI (XAI), SHAP, Integrated Gradients, mechanistic interpretability with Sparse Autoencoders, counterfactual recourse, fairness auditing, and EU AI Act compliance.
---

# Explainable AI (XAI), Interpretability & Fairness Auditing

## Core Mental Model: Faithfulness vs. Plausibility Separation

Never confuse a *plausible* heatmap or bar chart with a *faithful* mechanism. Post-hoc explainers approximate a complex model locally; if you do not audit attribution axioms (completeness, sensitivity, implementation invariance), test whether explanations change when weights are randomized, and separate *model-true* feature dependence from *data-true* causal structure, XAI becomes compliance theater. Pair input-output attributions (TreeSHAP, Integrated Gradients) with internal probing (Sparse Autoencoders and activation patching for deep/foundation models) and treat demographic slicing as continuous regression testing.

## Activation & Scope Boundaries

- **Activate for**: Feature attribution (SHAP, Integrated Gradients, Captum), mechanistic interpretability (SAEs, linear probes, activation patching), counterfactual recourse (DiCE/actionable constraints), algorithmic fairness/disparate impact audits, latent drift detection, and EU AI Act / NIST AI RMF Annex IV transparency evidence.
- **Route elsewhere**:
  - Train/test leakage, Pandera schema contracts, and deterministic pipelines -> [`reproducible-data-science`](../reproducible-data-science/SKILL.md).
  - LLM red-teaming, prompt-injection defense, and toxicity benchmarks -> [`ai-evaluation-safety`](../ai-evaluation-safety/SKILL.md).
  - PII anonymization, differential privacy, and GDPR/DPDP data masking -> [`privacy-engineering`](../privacy-engineering/SKILL.md).
  - Formal mathematical reports or regulator-facing whitepapers -> [`academic-report-writer`](../academic-report-writer/SKILL.md).

## 30-Year Veteran War Stories & Non-Obvious Failure Modes

1. **Collinearity Hiding Proxy Discrimination**: A consumer lending model dropped `race` and `zip_code`, yet `TreeExplainer(..., feature_perturbation="tree_path_dependent")` split attribution evenly across four correlated credit-utilization ratios, masking that a combination of `branch_distance` and `employer_naics` reconstructed protected status with 0.91 AUC. Always run adversarial proxy-reconstruction tests and group collinear features before signing off fairness.
2. **The Adebayo Saliency Illusion**: A medical imaging team trusted SmoothGrad/Grad-CAM overlays until a weight-randomization sanity check (reinitializing the final linear and conv layers) produced nearly identical edge-highlighted "explanations" for lung nodules. Never ship visual saliency without passing randomization and pixel-flipping faithfulness tests.
3. **Stale KernelSHAP Background Centroids**: Summarizing background distributions with pre-inflation 2021 transaction means caused `KernelExplainer` to assign massive positive fraud attribution to ordinary 2026 grocery amounts. Refresh background cohorts on rolling operational windows and verify additivity against live expectations.
4. **Infeasible Counterfactual Recourse**: Automated adverse-action notices told rejected borrowers to "decrease age by 7 years" or "gain 4 years of credit history in 30 days." Lock immutable and monotonic attributes before running recourse optimizers.

## 2026–2040 Interpretability & Compliance Stack

- **Tabular & Gradient-Boosted Models**: Prefer exact interventional `TreeExplainer` (breaking correlation leakage along the observational manifold when causal policy requires auditing feature usage) over `KernelExplainer`, and enforce Shapley additivity assertions in CI.
- **Deep Networks & Foundation/VLM Models**: Go beyond surface SHAP. Use **Sparse Autoencoders (SAEs)** to decompose superpositioned residual-stream activations into monosemantic concepts, verify causal necessity via **activation patching / ablation**, and monitor latent concept activation rates for silent distribution or bias drift.
- **EU AI Act High-Risk Readiness (Annex IV & Art. 13/14)**: Provide (1) global logic & feature sensitivity bounds, (2) local instance-level adverse-action reasons with verified fidelity, (3) subgroup error parity (Equalized Odds / False Negative Rate parity, not just Disparate Impact), and (4) post-market drift triggers tied to retraining gates.

## Execution Workflow & Verification Gates

### Step 1: Probe Runtime & Pipeline Parity
```bash
python -c "import shap, captum, sklearn; print('shap:', shap.__version__, 'captum:', captum.__version__)" 2>/dev/null || echo "Install shap/captum"
```
Verify that the explainer receives the exact fitted preprocessor/encoder pipeline used at inference time—explaining post-one-hot columns without regrouping yields misleading fragmented bars.

### Step 2: Faithful Attribution + Additivity Verification
```python
import numpy as np
import pandas as pd
import shap


def audited_tree_shap(model, X_bg: pd.DataFrame, X_eval: pd.DataFrame) -> tuple[np.ndarray, pd.DataFrame]:
    # Interventional perturbation breaks spurious correlation credit splitting when background is explicit.
    explainer = shap.TreeExplainer(model, data=X_bg.sample(min(len(X_bg), 256), random_state=42), feature_perturbation="interventional")
    exp = explainer(X_eval)
    vals = exp.values[:, :, 1] if exp.values.ndim == 3 else exp.values
    base = exp.base_values[:, 1] if np.ndim(exp.base_values) == 2 else exp.base_values

    preds = model.predict_proba(X_eval)[:, 1] if hasattr(model, "predict_proba") else model.predict(X_eval)
    # TreeExplainer in interventional probability mode sums directly to predicted probability.
    if not np.allclose(vals.sum(axis=1) + base, preds, atol=1e-3):
        raise AssertionError("Shapley completeness invariant failed: check link function or encoding mismatch")

    summary = pd.DataFrame({"feature": X_eval.columns, "mean_abs_shap": np.abs(vals).mean(axis=0)}).sort_values(
        "mean_abs_shap", ascending=False
    )
    return vals, summary
```

### Step 3: Quantitative Fairness & Faithfulness Gates
- **Additivity / Completeness Gate**: Assert `max(|sum(attributions) + baseline - f(x)|) < 1e-3` for TreeSHAP and Integrated Gradients (`n_steps >= 64` Gauss-Legendre).
- **Subgroup Parity Gate**: Compute Disparate Impact Ratio (`DIR = P(Y_hat=1|Protected) / P(Y_hat=1|Privileged) >= 0.80`), Equalized Odds (`|TPR_a - TPR_b| <= 0.05` and `|FPR_a - FPR_b| <= 0.05`), and subgroup calibration error (`ECE <= 0.03`).
- **Sanity & Deletion Gate**: Verify top-k attribution removal degrades model margin significantly faster than random feature masking (AUC of deletion curve).

## Deep References

- Read [references/attribution-axioms-and-pitfalls.md](references/attribution-axioms-and-pitfalls.md) for TreeSHAP interventional vs path-dependent math, Integrated Gradients baselines, Adebayo randomization checks, and SAE circuit auditing.
- Read [references/fairness-drift-and-eu-ai-act.md](references/fairness-drift-and-eu-ai-act.md) for Chouldechova/Kleinberg impossibility trade-offs, adversarial proxy-leakage probing, counterfactual feasibility constraints, and EU AI Act Annex IV mapping.

## Workflow Command Hooks

- **`/grill-me`**: Lock down before auditing or building explainers: (1) decision audience (regulator Annex IV, internal model debugger, or consumer adverse-action recourse — default: regulator + consumer recourse), (2) protected attributes and whether proxy reconstruction checks are permitted, (3) interventional vs observational Shapley framing, and (4) acceptable TPR/FPR parity delta (default: `<= 0.05`).
- **`/boost`**: Escalate when debugging conflicting SHAP vs permutation importance under severe multicollinearity, training/inspecting Sparse Autoencoders for transformer concept steering, or resolving Chouldechova fairness impossibility trade-offs between calibration and equalized odds.
- **`/learn`**: Record every discovered proxy feature cluster, unstable Integrated Gradients baseline, or subgroup drift incident into your automated CI fairness/faithfulness test suite.
- **`/automatic-choose-skills`**: Delegate data-leakage and seed-lineage fixes to `reproducible-data-science`, generative LLM red-teaming to `ai-evaluation-safety`, PII scrubbing in explanation artifacts to `privacy-engineering`, and formal audit report generation to `academic-report-writer`.
