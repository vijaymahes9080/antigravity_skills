# Attribution Axioms, Sanity Checks & Mechanistic Probing

## 1. Observational vs. Interventional SHAP

Choosing `feature_perturbation` changes the question you are answering:

| Mode | Question Answered | Failure Mode | When to Use |
|---|---|---|---|
| `tree_path_dependent` (observational) | Expected value conditioned on observed data correlations | Credits unused correlated proxies (`ice_cream_sales` gets credit for `drowning`) | Fast global exploration when correlated features move together |
| `interventional` (`data=X_bg`) | Model algebraic sensitivity when breaking correlation | Evaluates off-manifold unrealistic combinations if features are tightly coupled | Regulatory / causal policy audits asking "did the model *actually* use feature $j$?" |

**Collinear Feature Grouping**: When features are structurally linked (e.g., `age`, `years_since_birth`, or one-hot categories), sum Shapley values *additively* per semantic group (Shapley linearity axiom) before ranking top drivers.

## 2. Integrated Gradients & Baseline Trap

Integrated Gradients satisfies Completeness ($\sum_i \text{IG}_i(x) = F(x) - F(x')$) only if the baseline $x'$ represents a neutral informationless state:
- **Trap**: Using an all-zero image `[0, 0, 0]` attributes zero importance to genuinely black foreground pixels!
- **Fix**: Average over **Expected Gradients** (random samples from the training background) or Gaussian-blurred / uniform-noise baselines, and increase integration steps (`n_steps=64..128` via `gausslegendre`) until `|sum(IG) - (F(x) - F(x'))| < 1e-3`.

## 3. Mandatory Faithfulness Sanity Checks

Before trusting any local attribution or vision heatmap:
1. **Model Parameter Randomization (Adebayo Test)**: Randomize weights top-down (head -> backbone). If Spearman rank correlation between real and randomized attributions remains `> 0.30`, the explainer is an edge detector, not explaining the model.
2. **Faithfulness Deletion / Insertion Curve**: Mask top-$k$ attributed features/patches to background baseline and confirm model output margin drops sharply compared to random masking.

## 4. 2026+ Mechanistic Interpretability (SAEs & Activation Patching)

For deep transformers and VLMs where input-token SHAP is noisy or easily gamed:
1. **Sparse Autoencoders (SAEs)**: Project dense layer activations $h \in \mathbb{R}^d$ into an overcomplete sparse dictionary $z = \text{ReLU}(W_{\text{enc}} h + b_{\text{enc}}) \in \mathbb{R}^M$ ($M \gg d$, e.g., TopK or JumpReLU sparsity) so polysemantic neurons split into monosemantic interpretable latents.
2. **Causal Necessity (Activation Patching)**: Never stop at correlating a latent feature with text/images. Zero-ablate or clamp that latent during forward passes on a clean vs corrupted contrast pair and measure logit-difference recovery to prove causal circuit involvement.
3. **Concept Drift via Latent Telemetry**: Track rolling KL-divergence of top-500 SAE latent activation frequencies in production to catch semantic shifts before labeled ground truth arrives.
