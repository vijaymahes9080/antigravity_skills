---
name: academic-report-writer
description: Formal technical report writing, academic research papers, mathematical typography (LaTeX/Typst), methodology documentation, experimental findings, and publication-ready drafting.
---

# Academic Technical Report & Scientific Publishing Engineering

## 1. Core Mental Model: The Falsifiable, Reproducible Manuscript
A technical paper or scientific report is not a persuasive essay—it is an **auditable reproducibility contract**. Every claim in the prose must trace back to either (a) a verified primary citation (`DOI` / `arXiv` / `RFC`), (b) an explicitly stated assumption or mathematical derivation, or (c) an empirical artifact with uncertainty bounds, sample size, and test conditions.

## 2. Activation Scope & Exclusions
- **Activate on**: Academic papers (IEEE/ACM/NeurIPS/IMRaD), formal technical whitepapers, experimental methodology reports, mathematical typography in LaTeX (`biblatex` + `biber`) or Typst, BibTeX/CSL verification, and statistical/ablation reporting.
- **Exclude**: Casual blog posts, promotional product announcements, or executing experimental training/build scripts directly (hand off reproducible code pipelines to `reproducible-data-science`).

## 3. Manuscript Asset Discovery & Authoring Workflow
1. **Probe Local Manuscript Workspace**:
   ```powershell
   Get-ChildItem -Path . -Include "*.tex","*.typ","*.bib","*.csl","paper.md" -Recurse -Depth 3 -ErrorAction SilentlyContinue | Select-Object FullName
   ```
   Check compiler availability (`lualatex`/`xelatex`/`pdflatex`, `biber`, `typst`, `chktex`) before emitting build instructions.
2. **Enforce IMRaD + Falsifiability Structure**:
   - **Abstract (~180–220 words)**: Context gap, hypothesis/mechanism, experimental scope, quantified effect size with confidence/variance, and primary limitation.
   - **Introduction & Related Work**: Situate delta against verified prior work—never strawman baselines or cite secondary blog summaries.
   - **Formal Methodology & Notation**: Define every symbol on first appearance; include a dedicated notation summary table when derivations span >3 equations.
   - **Experimental Setup & Empirical Results**: Report exact software/hardware versions, seeds/runs ($n \ge 5$), dispersion ($\text{mean} \pm \text{SD}$ or median + IQR), effect sizes, and multiple-testing corrections (Holm-Bonferroni / Benjamini-Hochberg).
   - **Threats to Validity & Limitations**: Explicitly separate internal, external, construct, and statistical conclusion validity.
3. **Verify Every Citation Before Insertion**: Follow [references/citation-and-statistical-rigor.md](references/citation-and-statistical-rigor.md) to query Crossref/arXiv/OpenAlex, reject retracted ("zombie") papers, and audit statistical claims.
4. **Typeset for Zero-Defect Camera-Ready Output**: Follow [references/latex-typst-publishing.md](references/latex-typst-publishing.md) for `biblatex`+`biber` vs. Typst (`bibtyp`/`pergamon`), booktabs tables, vector figures, PDF/A & PDF/UA accessibility, and CRediT authorship metadata.

## 4. Production Failure Modes (Why Submissions Get Desk-Rejected)
1. **Fabricated DOIs & "Zombie" Retracted Citations**: LLM-synthesized BibTeX entries frequently merge real authors with wrong years/venues or cite papers retracted years ago. *Gate*: Query `https://api.crossref.org/works/{DOI}` and inspect `updated-by` / `update-to` (`update-type: retraction`) before finalizing `.bib`.
2. **Silent Train/Test Leakage & Baseline Skew**: Comparing a tuned proposed method using feature scaling fitted on the full dataset against an untuned baseline under outdated hyperparameters. *Gate*: Document split isolation and hyperparameter budgets symmetrically for all baselines.
3. **p-Hacking, HARKing & Missing Multiple-Comparison Adjustments**: Reporting raw $p < 0.05$ across 20 ablation hypotheses without Holm-Bonferroni or FDR control, or claiming significance without effect size ($d$, Cliff's $\delta$, or $\text{R}^2$).
4. **Notation Collisions & Dangling Symbols**: Reusing $k$ for cluster count in Section 3.1 and top-$k$ retrieval in Section 4.2, or dropping undefined subscripts inside `align` blocks.
5. **LaTeX Auxiliary Drift & Broken Cross-References (`??`)**: Running `pdflatex` once without `biber` + two resolving passes, or using `\label{}` *before* `\caption{}` inside `\begin{table}`, causing `[?]` and wrong section numbers in camera-ready PDFs.
6. **Rasterized Plots & Uninterpretable Grayscale Tables**: Embedding blurry 72-DPI PNG screenshots instead of vector PDF/SVG plots, or leaving color-only legends that fail grayscale print and WCAG contrast.

## 5. `/grill-me`, `/learn`, `/boost` & Skill Orchestration
- **`/grill-me` (Venue & Rigor Lock)**: Before drafting, ask one targeted question at a time: (1) *Target venue & template* (IEEE/ACM/NeurIPS LaTeX class, Typst report, or Markdown whitepaper)? (2) *Evidence boundary* (do all raw logs/CSV metrics already exist, or are claims still preliminary)? (3) *Citation standard* (BibLaTeX `biber`, IEEEtran, or APA 7th CSL)?
- **`/learn` (Lab House-Style & Notation Capture)**: Whenever a reviewer or co-author corrects notation conventions, journal macros, or statistical reporting norms, persist them via `/learn` into project `.agents/rules/` so multi-chapter theses and follow-up papers stay uniform.
- **`/boost` (Proof & Threat-Model Stress Test)**: Escalate to `/boost` when checking complex mathematical proofs for hidden boundary assumptions, designing confounding-variable ablation matrices, or reconciling contradictory empirical outcomes across runs.
- **`/automatic-choose-skills` Hand-Offs**: Source primary literature and verified DOIs from `technical-researcher`, audit experimental code reproducibility via `reproducible-data-science`, polish stiff/sloppy manuscript prose via `writing-humanizer-prose-polish`, and package multi-format deliverables via `document-maker`.

## 6. 2026–2040 Scholarly Publishing Standards
- **Automated Retraction & Provenance Hygiene**: Treat Crossref + Retraction Watch screening as mandatory pre-submission CI alongside `chktex`/Typst compile checks.
- **CRediT & Artifact Badges**: Document author contributions using the 14-role CRediT taxonomy and include persistent artifact DOIs (Zenodo/Software Heritage) for Artifact Evaluated / Reproducible badges.
- **Zero-Hype Scientific Register**: Ban promotional words (*"groundbreaking"*, *"revolutionary"*, *"state-of-the-art"* without exact benchmark citation) in favor of scoped, falsifiable empirical claims.
