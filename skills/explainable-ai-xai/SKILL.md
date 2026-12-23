---
name: explainable-ai-xai
description: Explainable AI (XAI) and model interpretability using SHAP, LIME, Integrated Gradients, feature attribution, model fairness auditing, and bias detection for tabular and deep learning models.
---

# Master Explainable AI (XAI) & Model Interpretability Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Artificial Intelligence, ML Governance & Data Science
- **Target Roles**: Explainable AI Specialist, Data Scientist, ML Governance Analyst
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "explainable ai", "xai", "shap values", "lime interpretability", "feature attribution", "model fairness", "bias detection", "model audit".
- **Contextual Inferences**: High-stakes ML models (finance, healthcare, credit scoring, hiring), EU AI Act / NIST AI RMF compliance audits.
- **Chained Predecessors**: `reproducible-data-science`, `task-decomposition`.
- **Explicit Exclusions**:
  - Do NOT use for raw hyperparameter optimization without interpretability requirements, or creative text generation where deterministic attribution is meaningless.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Environment & Model/Data Alignment
- Verify installed XAI libraries and align feature encodings/imputations with the training pipeline:
  ```bash
  python -c "import shap, lime; print('SHAP:', shap.__version__)" 2>/dev/null || echo "SHAP not installed"
  ```
- Use `search_web` to verify EU AI Act / NIST AI RMF compliance updates or SHAP/Captum API changes for newer PyTorch/XGBoost versions.

### Step 2: Global & Local Attribution (TreeSHAP / KernelSHAP)
- Use `shap.TreeExplainer` for tree ensembles (XGBoost, LightGBM, Random Forest) for exact polynomial-time attribution.
- Use `shap.KernelExplainer` with `shap.kmeans(X_train, 100)` background centroids for black-box or deep models.
  ```python
  import numpy as np
  import pandas as pd
  import shap

  def compute_model_explanations(model, X_val: pd.DataFrame):
      explainer = shap.TreeExplainer(model)
      shap_values = explainer(X_val)
      importance_df = pd.DataFrame({
          "feature": X_val.columns,
          "mean_abs_shap": np.abs(shap_values.values).mean(axis=0),
      }).sort_values("mean_abs_shap", ascending=False)
      return explainer, shap_values, importance_df
  ```

### Step 3: Fairness & Disparate Impact Auditing
- Compute Disparate Impact Ratio across protected attributes:
  `DIR = P(Y=1 | Protected) / P(Y=1 | Privileged)`
- Flag disparate impact if `DIR < 0.80` (the 80% rule) and report demographic parity / equalized odds gaps.

## 4. Efficiency, Effectiveness & Creativity
- **Background Summarization**: Never run exact `KernelExplainer` on >500 background rows—use `shap.kmeans(X_train, 100)` to cut runtime by 100x with minimal approximation error.
- **PII Redaction**: Strip or hash sensitive identifiers (SSN, medical IDs) before generating HTML/PNG explanation artifacts.

## 5. Verification Gates & Quality Standards
- **Additivity Gate**: Mathematically verify Shapley additivity (`sum(shap_values) + expected_value ≈ model_output`):
  ```python
  assert np.allclose(
      shap_values.values.sum(axis=1) + explainer.expected_value,
      model.predict_proba(X_val)[:, 1],
      atol=1e-3,
  )
  ```
- **Test Gate**: `pytest tests/test_model_explainability.py -v`

## 6. Anti-Patterns & Edge Cases
- **Unscaled/Mismatched Encodings**: Passing raw strings to an explainer when the model expects ordinal/one-hot encoded features.
- **Correlation Blindness**: Interpreting SHAP values for highly collinear features as independent causal effects without grouping or noting multicollinearity.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Actionable Over Decorative**: Explanations must tell a human *what changes the decision* (counterfactuals, faithful SHAP/IG attributions, calibrated uncertainty)—not just produce pretty heatmaps.
- **Fairness as Continuous Testing**: Slice performance across protected and operational cohorts, watch for proxy-feature leakage, and re-audit whenever distributions drift.
- **Honest Limits**: Clearly distinguish correlation-based local attributions from true causal inference.
