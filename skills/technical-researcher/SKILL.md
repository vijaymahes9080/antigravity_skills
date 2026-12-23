---
name: technical-researcher
description: Conduct rigorous technical research, literature reviews, primary source verification, academic citation (APA/BibTeX), benchmark evaluation, and technology radar assessments.
---

# Master Technical Research & Literature Synthesis

## 1. Intended Role & Domain
- **Primary Domain**: Data, Research & Academic Engineering
- **Target Roles**: Technical Researcher, Technology Analyst, Literature Review Specialist
- **Architectural Layer**: Layer 2 (Specialized Research & Synthesis)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "technical research", "literature review", "research synthesis", "compare state of the art", "technology evaluation", "verify primary sources", "academic citations".
- **Contextual Inferences**: Investigating new software architectures, evaluating competing libraries, summarizing scientific papers, building technology radars.
- **Explicit Exclusions**:
  - Routine code refactoring without research questions.
  - Generating generic promotional marketing copy.

## 3. Real-Time Execution & Research Workflow

### Step 1: Hypothesis & Scope Definition
Formulate clear, falsifiable research questions, target domains, and citation format requirements (APA 7th, IEEE, BibTeX). Ground in the current project if applicable:
```powershell
Get-Content package.json -ErrorAction SilentlyContinue
Get-Content pyproject.toml -ErrorAction SilentlyContinue
```

### Step 2: Live Primary Source Discovery
Use `search_web` to prioritize peer-reviewed literature (arXiv, ACM, IEEE), official RFC specifications, maintained release notes, and authoritative benchmark studies. Disregard uncredited SEO blog posts.
- For GitHub-hosted technologies, inspect live repository health (stars, recent commits, open issues) via `gh repo view <owner/repo>` if `gh` CLI is available.

### Step 3: Evidence Extraction & Verification
Extract empirical data: throughput, memory overhead, p99 latency, and hardware constraints. Record publication date, experimental methodology, and test conditions.

### Step 4: Comparative Analysis & Trade-off Synthesis
```markdown
| Technology | License | Maturity | Strengths | Limitations | Optimal Use Case |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **FastAPI** | MIT | 6+ yrs (Active) | Native async, Pydantic V2 | Async discipline required | High-throughput APIs |
| **Django** | BSD-3 | 19+ yrs (Mature) | Built-in ORM, Admin, Auth | Monolithic, heavier memory | Enterprise CRUD apps |
```

### Step 5: Report & Citation Compilation
Format findings with formal citations, persistent identifiers (DOIs, arXiv IDs, RFC numbers), and actionable engineering recommendations.

## 4. Efficiency, Effectiveness & Creativity
- **Parallel Source Triangulation**: Run multiple targeted `search_web` queries simultaneously (e.g., official docs + recent benchmark + known GitHub issues) to separate marketing claims from production reality.
- **Maturity Tagging**: Explicitly distinguish **Mature / Industry Standard** vs **Emerging** vs **Experimental Pre-Alpha** with the research date.

## 5. Verification Gates & Quality Standards
- [ ] Every cited paper, RFC, or benchmark resolves to a verified primary source (no fabricated DOIs, URLs, or author names).
- [ ] Conflicting benchmark data between sources documents both methodologies and hardware setups transparently.
- [ ] Comparative matrix has all cells populated without contradictory claims.

## 6. Anti-Patterns & Edge Cases
- **Citation Hallucination**: Never invent a DOI, arXiv ID, or benchmark number from memory; verify via `search_web`.
- **Stale Technology Claims**: Always note the publication/release date; a 2022 benchmark may be obsolete today.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Primary Sources Only**: Verify claims against official specs, papers, release notes, and real benchmarks—flag outdated training-data assumptions and unverified blog lore explicitly.
- **Structured Skepticism**: Compare competing approaches across clear axes (correctness, latency, cost, maintenance, lock-in) and note what would change your recommendation.
- **Traceable Citations**: Cite exact URLs/dates/versions so every decision remains auditable months later.
