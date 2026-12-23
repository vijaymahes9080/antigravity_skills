# Google XYZ Impact Bullets & Level Calibration Reference

Use this reference to convert generic task descriptions into high-signal, level-accurate engineering impact bullets without fabricating metrics.

---

## 1. The Google XYZ Formula With Scale Anchors

> **Template**: `Accomplished [X: business or system outcome], as measured by [Y: quantified delta + baseline + scale], by doing [Z: concrete technical mechanism].`

### Weak-to-Strong Domain Transformations
| Domain | Weak Duty Bullet | Truthful High-Signal XYZ Bullet |
| :--- | :--- | :--- |
| **Backend / DB** | *Optimized slow SQL queries and added caching.* | *Cut checkout API p99 latency by **54% (780ms -> 360ms)** at **1,200 RPS** by replacing correlated subqueries with partial PostgreSQL indexes and Redis read-through caching.* |
| **AI / RAG** | *Built an LLM RAG pipeline for customer docs.* | *Raised support-bot answer faithfulness from **68% to 91%** across **14k enterprise docs** by pairing BM25 + dense hybrid retrieval with cross-encoder reranking and citation checks.* |
| **Cloud / DevOps** | *Managed CI/CD pipelines and Kubernetes clusters.* | *Reduced production deploy rollback time from **22 min to <90 sec** across **18 microservices** by migrating Jenkins scripts to GitHub Actions + ArgoCD progressive canary gates.* |
| **Security** | *Fixed security vulnerabilities in web apps.* | *Eliminated **11 high-severity IDOR/SQLi paths** prior to SOC 2 audit by enforcing parameterized queries and centralized OPA policy checks in CI.* |

---

## 2. Seniority Signal Calibration (What Hiring Managers Scan For)

| Level | Primary Ownership Signal | Verb & Scope Shift |
| :--- | :--- | :--- |
| **Junior / Mid (IC2–IC3)** | Reliable feature delivery, bug elimination, test coverage, latency/memory wins within a service | *Implemented, Built, Automated, Refactored, Instrumented* |
| **Senior (IC4–IC5)** | Ambiguity resolution, end-to-end architecture of multi-service systems, reliability SLOs, mentoring | *Architected, Led, Eliminated, Redesigned, Established* |
| **Staff+ / Principal (IC6+)** | Org-wide platform leverage, unit-cost economics, RFC consensus across teams, multi-quarter durability | *Unified, Governed, Saved $X/yr across N teams, Defined org standard* |

---

## 3. Extracting Honest Metrics When the Candidate Has None
Never invent percentages. When a draft says *"Built internal dashboard"*, interview the candidate (via `/grill-me`) along four safe measurement axes:
1. **Volume / Scale**: How many users, requests/sec, rows, repos, or microservices did it serve?
2. **Time Saved**: Did a manual 4-hour weekly chore drop to a 3-minute CLI command?
3. **Reliability / Defect Reduction**: Did on-call pages, build failures, or data-sync retries drop noticeably?
4. **Cost / Footprint**: Did container memory, CI minutes, or cloud instance tier shrink?

If no hard percentage was tracked, state **verifiable scope** honestly (e.g., *"serving 40+ internal engineers across 6 repositories"*) rather than guessing a fake percentage.

---

## 4. Truthful Transferable Skill Framing
- **Exact match missing, adjacent tool owned**: Frame in `Technical Skills` or bullets truthfully—e.g., `Cloud: AWS (ECS, RDS, S3, IAM); Terraform IaC` rather than claiming `GCP` experience never held.
- **Terminology alignment**: If the candidate wrote *"Containerized Python services and wrote deployment YAML"* for Kubernetes, using the industry term `Kubernetes` is truthful alignment, not fabrication.
