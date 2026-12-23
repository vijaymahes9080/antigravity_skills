# Citation Integrity & Statistical Rigor Reference

Use this reference before freezing any `.bib` bibliography or empirical Results/Discussion section.

---

## 1. Automated DOI & Retraction Verification (Crossref + Retraction Watch)

Crossref integrates the **Retraction Watch** database directly into its production REST API (`https://api.crossref.org/works/{DOI}`). Every cited DOI should pass both existence and retraction checks:

```powershell
# PowerShell: verify a DOI resolves and check for retraction/correction notices
$doi = "10.1145/3292500.3330919"
$res = Invoke-RestMethod -Uri "https://api.crossref.org/works/$doi" -Headers @{ "User-Agent" = "AcademicAudit/1.0 (mailto:research@example.org)" }
$msg = $res.message
[PSCustomObject]@{
  Title      = ($msg.title -join "; ")
  Year       = $msg.issued.'date-parts'[0][0]
  Container  = ($msg.'container-title' -join "; ")
  UpdatedBy  = ($msg.'updated-by' | ForEach-Object { "$($_.'update-type'): $($_.'DOI')" }) -join ", "
} | Format-List
```

### Red-Flag Rejection Rules
- **404 / Unresolved DOI**: Never guess or reconstruct a DOI string from memory; verify via `search_web` or Crossref `/works?query=...`.
- **`updated-by` with `update-type: retraction`**: Remove the citation unless explicitly discussing the retraction itself; citing retracted work as valid evidence ("zombie citation") invalidates literature synthesis.
- **`expression_of_concern` or `correction`**: Inspect the linked notice before relying on contested numerical claims.
- **arXiv Preprint vs. Peer-Reviewed Version**: Prefer the published journal/conference DOI when one exists (`journal-ref` in arXiv metadata); retain the `arXiv:YYMM.NNNNN` ID only when citing genuine preprints with explicit `(Preprint)` status.

---

## 2. Statistical Reporting & Anti-p-Hacking Checklist

| Defect | Diagnostic Signal | Mandatory Remedy |
| :--- | :--- | :--- |
| **Point Estimates Without Dispersion** | Table reports `94.2%` accuracy with no variance or run count | Report $\text{mean} \pm \text{SD}$ (or median + IQR) across $n \ge 5$ random seeds, plus 95% confidence intervals |
| **p-Value Alone Without Effect Size** | *"Significant ($p = 0.03$)"* on $N = 100{,}000$ samples | Report standardized effect size (Cohen's $d$, Hedges' $g$, or Cliff's $\delta$ for non-parametric distributions) |
| **Unadjusted Multiple Comparisons** | Testing 15 metrics/datasets at $\alpha = 0.05$ | Apply **Holm-Bonferroni** (FWER) or **Benjamini-Hochberg** (FDR) correction and report adjusted $p_{\text{adj}}$ |
| **Normality Assumption Abuse** | Using Student's $t$-test on heavily skewed latency/throughput data | Check skewness/outliers; use **Wilcoxon signed-rank**, **Mann-Whitney $U$**, or **paired bootstrap resampling** (10,000 resamples) |
| **Train/Test Contamination** | Normalization, tokenization vocab, or feature selection fitted before split | Fit all preprocessing strictly inside training folds; audit deduplication across near-duplicate benchmarks |

---

## 3. Threats to Validity Template (4 Axes)

Every empirical systems or ML paper must address all four validity axes explicitly in Discussion:
1. **Internal Validity**: Confounders in experimental execution (hardware thermal throttling, warm vs. cold caches, unequal hyperparameter search budgets).
2. **External Validity**: Generalization limits beyond tested datasets, languages, or hardware topologies.
3. **Construct Validity**: Whether the proxy metric (e.g., perplexity, BLEU, synthetic latency) faithfully measures the real-world phenomenon claimed in the Introduction.
4. **Statistical Conclusion Validity**: Sample sizes, seed independence, variance assumptions, and multiple-testing controls.
