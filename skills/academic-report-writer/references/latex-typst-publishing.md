# LaTeX (`biblatex` + `biber`) & Typst Publishing Reference

Use this reference when configuring manuscript toolchains, tables, cross-references, and camera-ready PDF deliverables.

---

## 1. Toolchain Selection: LaTeX vs. Typst (2026+)

| Criterion | LaTeX + `biblatex` + `biber` | Typst (0.12+ / Universe) |
| :--- | :--- | :--- |
| **Publisher Acceptance** | **Universal** for IEEE (`IEEEtran`), ACM (`acmart`), NeurIPS, Springer LNCS source submissions | Accepted wherever PDF-only submission is allowed; check venue rules before using `.typ` for `.tex`-mandatory journals |
| **Compile Loop** | Multi-pass (`lualatex` -> `biber` -> `lualatex` x2), 10–90s on monographs | Incremental Rust compiler (< 1s live preview), native `.bib` + Hayagriva + CSL styles |
| **Unicode & Fonts** | Prefer `lualatex` or `xelatex` + `fontspec` over legacy `pdflatex` for UTF-8/math | Native UTF-8, modern OpenType & math support out of the box |
| **Bibliography Control** | Unmatched `biber` sorting, `refsection` per chapter, `\textcite` / `\parencite` | Native CSL (`#bibliography("refs.bib", style: "ieee")`) plus `bibtyp` / `pergamon` packages |

---

## 2. Canonical LaTeX Hygienic Patterns

### Correct Compile Sequence & Linting
```powershell
# Preferred clean build using latexmk (handles biber + multi-pass cross-refs automatically)
latexmk -lualatex -interaction=nonstopmode -halt-on-error main.tex
chktex -q -n1 -n8 main.tex
```

### Publication-Grade Table Rules
1. Always use `\usepackage{booktabs}` (`\toprule`, `\midrule`, `\bottomrule`)—**never** vertical rules (`|l|c|r|`) or double `\hline\hline`.
2. Place `\caption{...}` **above** tables (and **below** figures), and always place `\label{tab:...}` *after* `\caption{}` so numbering binds to the float caption rather than the enclosing section.
3. Bold only the statistically superior entry (not noisy ties); align decimal columns with `siunitx` (`S` column type).
4. Reference every float in prose with `\autoref{}` or `\cref{}` (`cleveref`)—never hardcode *"Table 2"*.

```latex
\usepackage{booktabs,siunitx}
\begin{table}[t]
\centering
\caption{End-to-end p99 latency and peak RSS across five seeded runs ($\text{mean} \pm \text{SD}$).}
\label{tab:latency_rss}
\begin{tabular}{l S[table-format=2.1]@{${}\pm{}$}S[table-format=1.1] S[table-format=3.0]}
\toprule
\textbf{Pipeline} & \multicolumn{2}{c}{\textbf{p99 Latency (ms)}} & \textbf{Peak RSS (MB)} \\
\midrule
Baseline FP16 & 42.1 & 1.8 & 812 \\
INT4 + PagedKV & \textbf{16.8} & \textbf{0.7} & \textbf{294} \\
\bottomrule
\end{tabular}
\end{table}
```

---

## 3. Accessibility, CRediT & Camera-Ready Traps
- **PDF/A & PDF/UA Compliance**: Enable LaTeX `DocumentMetadata{pdfstandard=ua-2, tagging=on}` (modern TeX Live 2024+) or Typst `pdf(standards: ("ua-1",))`, provide `alt` text on figures, and embed all fonts (`pdffonts main.pdf` shows `emb: yes` for every font).
- **Vector Figures**: Export Matplotlib/R plots as cropped vector `.pdf` or `.svg` (for Typst) using colorblind-safe palettes (Okabe-Ito / Viridis) and distinct line dashes/markers so grayscale print remains readable.
- **CRediT Taxonomy**: Explicitly credit contributors using standardized roles (*Conceptualization, Methodology, Software, Validation, Formal analysis, Writing – original draft, Writing – review & editing*) in an Author Contributions section.
