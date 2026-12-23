# Fairness Metrics, Counterfactual Recourse & EU AI Act Compliance

## 1. The Fairness Impossibility Theorem in Practice

By the Chouldechova / Kleinberg theorem, when base rates differ across demographic groups ($P(Y=1|G=a) \neq P(Y=1|G=b)$), a non-trivial imperfect classifier **cannot simultaneously satisfy**:
1. **Demographic Parity** ($P(\hat{Y}=1|G=a) = P(\hat{Y}=1|G=b)$),
2. **Equalized Odds** (equal TPR and equal FPR across groups), and
3. **Calibration Within Groups** ($P(Y=1|\hat{p}=s, G=a) = P(Y=1|\hat{p}=s, G=b) = s$).

**Veteran Decision Rule**:
- **Credit/Medical Risk Scoring** (probabilities drive downstream pricing/triage): Preserve **calibration within groups** + audit **FNR/TPR parity**; never blindly force equal selection rates via post-hoc thresholds without legal/domain sign-off.
- **Hiring/Admissions Screening**: Enforce **Disparate Impact Ratio (`DIR >= 0.80`)** and **Equal Opportunity (TPR parity)**, audited per intersectional slice (`gender x age_band`, not marginal columns alone).

## 2. Adversarial Proxy-Leakage Probing

Dropping sensitive columns ("fairness through unawareness") routinely fails:
```python
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score

# Train a probe to predict protected attribute A from model features X (or latent embeddings H).
probe_auc = cross_val_score(LogisticRegression(max_iter=1000), X_features, sensitive_attr, cv=5, scoring="roc_auc").mean()
# If probe_auc > 0.70, features encode strong proxies requiring causal/decorrelation review.
```

## 3. Actionable Counterfactual Recourse Constraints

When generating customer-facing explanations ("what would change your outcome?"):
- **Hard Immutability**: Freeze `age`, `national_origin`, `sex`, and historical events (`past_bankruptcies` cannot decrease).
- **Monotonicity**: Enforce directional bounds (e.g., `years_education` can only increase; `debt_to_income` reduction must remain within plausible 12-month bounds).
- **Plausibility / Density Penalty**: Constrain counterfactuals near the observed data manifold (e.g., LOF/k-NN distance penalty) so recourse doesn't suggest impossible combinations like `$200k income` with `part_time_student` status.

## 4. EU AI Act High-Risk Compliance Mapping

For High-Risk systems (Annex III: employment, credit, essential public services, medical/safety components):
1. **Annex IV Technical Documentation**: Record training/validation cohort demographics, preprocessing transformations, global sensitivity bounds, and known failure modes.
2. **Article 13 Transparency**: Supply deployers with calibrated uncertainty estimates, feature-group attributions, and clear operational boundaries (out-of-distribution rejection thresholds).
3. **Article 14 Human Oversight**: Expose contestable local factors rather than opaque risk scores alone to prevent automation bias.
4. **Post-Market Monitoring**: Pair PSI/KS feature drift with subgroup calibration drift and SAE latent activation monitors; trigger automated alerts before `DIR < 0.80` or `ECE > 0.05`.
