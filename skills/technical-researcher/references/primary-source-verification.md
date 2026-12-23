# Primary Source & OSS Repository Verification Reference

Use this reference to verify literature identifiers, retraction status, CVE advisories, and OSS maintenance health before citing any technology or paper.

---

## 1. Source Credibility Tiers

| Tier | Source Class | Admissibility Rule |
| :--- | :--- | :--- |
| **Tier 1 (Authoritative)** | Official specs (IETF RFCs, W3C, NIST FIPS, ISO), upstream release tags/changelogs, peer-reviewed conference/journal papers, NVD/GHSA advisories | Cite directly with version, publication date, and persistent ID |
| **Tier 2 (Empirical Preprints & Consortia)** | arXiv / OpenAlex preprints, OWASP, CNCF TAG reports, reproducible open benchmark harnesses (with raw configs) | Cite with explicit `(Preprint)` or harness-version caveat |
| **Tier 3 (Practitioner Engineering)** | Production postmortems and engineering blogs from systems teams | Use for operational lessons; corroborate quantitative claims |
| **Rejected (Non-Evidence)** | Undated SEO listicles, anonymous social threads, AI-rewritten aggregator blogs | **Do not cite** as technical evidence |

---

## 2. Live API Verification Probes (PowerShell)

### Verify DOI + Retraction Status (Crossref + Retraction Watch)
```powershell
$doi = "10.1145/3589334.3645324"
$r = Invoke-RestMethod "https://api.crossref.org/works/$doi"
[PSCustomObject]@{
  Title     = ($r.message.title -join " ")
  Published = ($r.message.published.'date-parts'[0] -join "-")
  UpdatedBy = ($r.message.'updated-by' | ConvertTo-Json -Compress)
}
```

### Verify arXiv Preprint & Check If Published (`journal_ref` / `doi`)
```powershell
$arxivId = "2404.19756"
[xml]$feed = Invoke-RestMethod "https://export.arxiv.org/api/query?id_list=$arxivId"
$entry = $feed.feed.entry
[PSCustomObject]@{
  Title     = ($entry.title -replace '\s+', ' ').Trim()
  Published = $entry.published
  DOI       = $entry.doi.'#text'
  Journal   = $entry.journal_ref.'#text'
}
```

### Inspect OSS Repository Health & Bus Factor (`gh` CLI)
```powershell
# Check commit recency, license, archived status, and latest release
gh repo view owner/repo --json name,licenseInfo,isArchived,pushedAt,stargazerCount,latestRelease
```

---

## 3. Dependency & Supply-Chain Red Flags
Flag any candidate technology exhibiting:
- `isArchived: true` or zero non-bot commits in the last 12 months without explicit "feature-complete" status.
- Unresolved critical CVEs (`GHSA` / `OSV`) or unmaintained transitive native extensions.
- Ambiguous or viral license shifts (`AGPL-3.0`, `SSPL`, `BSL-1.1` conversion windows) incompatible with the target distribution model.
