---
name: academic-report-writer
description: Formal technical report writing, academic research papers, mathematical typography (LaTeX), methodology documentation, experimental findings, and publication-ready drafting.
---

# Master Academic Technical Report & Scientific Writing

## 1. Intended Role & Domain
- **Primary Domain**: Research, Documentation & Academic Publishing
- **Target Roles**: Academic Report Writer, Research Scientist, Technical Whitepaper Author
- **Architectural Layer**: Layer 2 (Specialized Technical Writing)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "academic paper", "technical report", "write research paper", "latex report", "methodology documentation", "scientific paper draft", "experiment findings report".
- **Contextual Inferences**: Academic paper authoring, technical whitepapers, engineering specifications, experimental documentation.
- **Explicit Exclusions**:
  - Informal chat messages, social media posts, or marketing newsletters.
  - Executing code or software build commands.

## 3. Real-Time Execution & Research Workflow

### Step 1: Discover Existing Manuscript Assets & Toolchain
```powershell
Get-ChildItem -Path . -Include "*.tex","*.bib","paper.md" -Recurse -Depth 3 -ErrorAction SilentlyContinue | Select-Object FullName
```
- If compiling LaTeX locally, verify `pdflatex` / `xelatex` / `bibtex` availability.
- Use `search_web` to verify exact DOIs, arXiv IDs, and BibTeX metadata for every cited work.

### Step 2: Structure in IMRaD Format
1. **Abstract (~200 words)**: Problem, Proposed Solution, Methodology, Quantitative Results, Core Implication.
2. **Introduction & Related Work**: Historical context, SOTA limitations, explicit novel contributions.
3. **Formal Methodology & Math**: System architecture, algorithms, and LaTeX notation (`$...$`, `$$...$$`) with every variable defined on first appearance.
4. **Experimental Setup & Empirical Results**: Quantitative tables, comparative charts, and statistical significance (p-values, confidence intervals).
5. **Discussion, Limitations & Future Work**: Edge cases, trade-offs, and threats to external validity.

### Step 3: Publication-Grade Table & Citation Formatting
```latex
\begin{table}[h]
\centering
\caption{Comparative Inference Latency and Model Memory Footprint across Quantization Schemes.}
\label{tab:inference_benchmarks}
\begin{tabular}{lccc}
\hline
\textbf{Quantization} & \textbf{Memory (GB)} & \textbf{Latency (ms)} & \textbf{Perplexity} \\
\hline
FP16 (Baseline) & 16.2 & 42.1 & 5.82 \\
INT8 (SmoothQuant) & 8.4 & 24.3 & 5.89 \\
INT4 (AWQ) & 4.6 & 16.8 & 6.04 \\
\hline
\end{tabular}
\end{table}
```

## 4. Efficiency, Effectiveness & Creativity
- **Inline Cross-Referencing**: Every figure and table must be explicitly referenced and explained in running prose (e.g., *"As demonstrated in Table 2..."*).
- **Chained Inputs**: Pair with `technical-researcher` for primary source DOIs and `reproducible-data-science` for verified experimental metrics.

## 5. Verification Gates & Quality Standards
- [ ] Zero AI buzzwords or vague hyperbole (*groundbreaking*, *revolutionary*, *game-changing*); neutral, objective scientific tone.
- [ ] Zero broken cross-references (`??` in LaTeX output or broken Markdown anchors).
- [ ] All equations parse cleanly and all variables are defined upon first use.
- [ ] Zero proprietary enterprise secrets, unreleased patient data, or unanonymized user surveys.

## 6. Anti-Patterns & Edge Cases
- **Placeholder Citations**: Never leave `[CITATION NEEDED]` or fabricated DOIs; verify via `search_web` / Crossref before inserting.
- **Unexplained Tables**: Never drop a table or figure without interpreting its key takeaways in the body text.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Precision & Falsifiability**: State hypotheses, methodology, assumptions, limitations, and statistical rigor explicitly—never dress weak correlations up as breakthroughs.
- **Publication-Grade Typography**: Use clean LaTeX math, consistent notation tables, legible figures with self-contained captions, and verified BibTeX/APA citations.
- **Zero Fabricated References**: Every cited paper, metric, and benchmark must come from real verified sources.
