---
name: ats-resume-optimizer
description: Optimize software engineering resumes against target job descriptions for Applicant Tracking Systems (ATS), keyword frequency matching, Google XYZ impact bullet formatting, and structural readability.
---

# Master ATS Resume Optimization & Job Description Analysis

## 1. Intended Role & Domain
- **Primary Domain**: Career & Professional Development
- **Target Roles**: ATS Resume Optimizer, Job Description Analyst, Technical Career Coach
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "optimize resume", "ats score", "match job description", "resume review", "tailor resume", "bullet points xyz formula", "ats resume check".
- **Contextual Inferences**: Candidates preparing job applications, optimizing technical portfolios, analyzing job postings for core competencies.
- **Explicit Exclusions**:
  - Do NOT fabricate candidate experience, invent fake credentials, inflate titles/dates, or insert invisible white-text keyword stuffing.
  - Do NOT use for reviewing non-career software codebases.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Role & Market Calibration
- If the target role or company uses specialized domain terminology (e.g., *Platform Engineering*, *Staff ML Systems*, *FinOps*), use `search_web` to verify current industry-standard skill taxonomies and ATS keyword norms for that role.
- Parse the target JD to extract three tiers:
  - **Hard Skills & Languages**: e.g., Python, TypeScript, Go, SQL.
  - **Frameworks & Infrastructure**: e.g., FastAPI, React 19, Kubernetes, Terraform, AWS.
  - **Architectural & Soft Competencies**: e.g., distributed systems, CI/CD, cross-functional leadership.

### Step 2: Baseline & Gap Analysis
Compare the candidate's existing resume against the JD keyword ledger:
- **Matched**: Present in both resume and JD.
- **Implicit / Under-represented**: Candidate has the experience but used different terminology (e.g., "container orchestration" vs "Kubernetes").
- **True Gaps**: Unpossessed skills (never fabricate; instead surface adjacent transferable skills).

### Step 3: Google XYZ Bullet Point Transformation
Rewrite experience bullets using the Google XYZ formula:
> *"Accomplished **[X]**, as measured by **[Y]**, by doing **[Z]**."*
- Start every bullet with a strong active verb (*Architected, Engineered, Optimized, Reduced, Accelerated*).
- Example: Replace *"Improved API performance"* with *"Reduced API p99 latency by 45% (850ms to 460ms) by implementing Redis read-through caching and composite PostgreSQL indexes."*

### Step 4: ATS Formatting & Structural Sanitization
- Eliminate parsing hazards: multi-column tables, graphics, text boxes, headers/footers with contact info, and non-standard section names.
- Enforce standard section headers: `Summary`, `Technical Skills`, `Professional Experience`, `Projects`, `Education`.
- Categorize Technical Skills cleanly:
  - **Languages**: Python, TypeScript, Go, SQL
  - **Frameworks & Libraries**: FastAPI, React 19, Next.js, PyTorch
  - **Cloud & DevOps**: AWS (ECS, S3, IAM), Docker, GitHub Actions, Terraform
  - **Databases & Tools**: PostgreSQL, Redis, Qdrant, Git, Linux

### Step 5: Keyword Density & Authenticity Verification
Ensure core JD keywords appear organically 2–4 times across `Summary`, `Technical Skills`, and `Professional Experience` without stuffing.

## 4. Efficiency, Effectiveness & Creativity
- **Automated Keyword Coverage Probe**: Run a fast PowerShell check to compute keyword match percentage between `resume.md` and `jd.txt`:
  ```powershell
  $resume = Get-Content resume.md -Raw
  $keywords = @('Python','FastAPI','PostgreSQL','Docker','Kubernetes','CI/CD')
  $results = $keywords | ForEach-Object {
    [PSCustomObject]@{ Keyword = $_; Matched = ($resume -match [regex]::Escape($_)) }
  }
  $results | Format-Table -AutoSize
  $coverage = ($results | Where-Object Matched).Count / $keywords.Count * 100
  Write-Output "Keyword Coverage: $([math]::Round($coverage, 1))%"
  ```
- **Transferable Framing**: When a candidate lacks a specific tool (e.g., GCP) but has AWS, frame it as *"Cloud Infrastructure (AWS ECS/S3/IAM; transferable to GCP)"* only if truthful.

## 5. Verification Gates & Quality Standards
- [ ] ATS keyword coverage ratio >= 80% of core technical keywords (for genuinely possessed skills).
- [ ] 100% of experience bullets use active verbs and include quantified metrics (or clear scope/scale).
- [ ] Every work experience entry contains: Role Title, Company Name, Dates (`Month Year`), and 3–5 impact bullets.
- [ ] Zero parsing hazards (no tables, images, or multi-column layouts).
- [ ] Personal contact info (phone, home address) sanitized if saving reports to shared workspaces.

## 6. Anti-Patterns & Edge Cases
- **Fabrication**: Never invent employment history, degrees, or unpossessed skills.
- **Keyword Stuffing**: Repeating a keyword 10+ times or hiding white text triggers modern ATS spam filters (Workday, Greenhouse, Lever, Ashby).
- **Vague Buzzwords**: Avoid *"hard-working team player"* or *"responsible for"*; replace with concrete engineering outcomes.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Truthful Impact First**: Frame bullets in crisp Google XYZ form (*Accomplished X as measured by Y by doing Z*)—never fabricate metrics or keyword-stuff unreadable nonsense.
- **Dual-Audience Design**: Pass ATS parsing cleanly (standard headings, plain linear layout, exact role keywords) while captivating a human recruiter in a **6-second scan**.
- **Tailor Relentlessly**: Align top bullets and projects directly to the target job's highest-signal requirements.
