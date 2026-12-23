---
name: github-portfolio-analyst
description: Comprehensive GitHub profile and open-source portfolio auditing, README storytelling, code quality assessments, contribution graph strategy, and personalized career roadmaps.
---

# Master GitHub Portfolio & Career Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Career & Professional Engineering Branding
- **Target Roles**: GitHub Portfolio Analyst, Technical Career Advisor, Open-Source Strategist
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"github portfolio audit"`, `"portfolio review"`, `"github readme review"`, `"career roadmap planner"`, `"project recommendations"`, `"open source contribution advice"`.
- **Contextual Inferences**: Engineers preparing for senior/staff roles, job transitions, or recruiter/hiring-manager technical screening.
- **Chained Predecessors**: `ats-resume-optimizer`.
- **Explicit Exclusions**:
  - Routine internal commits or proprietary client code not meant for public portfolios.
  - Non-technical artistic/design portfolios.

## 3. Real-Time Execution & Research Workflow
1. **Live Repository, PR & History Inspection**:
   ```bash
   gh auth status
   gh repo list --limit 10 --json name,stargazerCount,primaryLanguage,updatedAt,isArchived
   gh pr list --state merged --limit 10 --json title,mergedAt
   git log -n 15 --oneline
   ```
2. **Profile First-Impression Audit**:
   - Verify bio clarity, pinned repositories (target: 1 flagship full-stack/distributed system, 1 deep systems/algorithmic tool, 1 active OSS contribution), and pinned-repo diversity.
3. **Flagship Repository Deep-Dive (Five-Second Rule)**:
   - Within 5 seconds, an engineering manager must see:
     1. Clear problem statement & measurable capability.
     2. Live demo link or asciinema recording.
     3. Architecture diagram (Mermaid).
     4. Passing CI/CD badge & one-command local startup (`docker compose up -d`).
4. **Code Hygiene & Security Check**:
   - Audit commit messages (conventional commits vs. `"fix"`/`"update"`), `.gitignore` completeness, test suite presence, and secret hygiene.
5. **Gap Analysis & 6-Month Roadmap**:
   - Recommend 2–3 non-trivial projects (e.g., distributed task queue, local RAG engine, eBPF/CLI profiler) and map a 6-month milestone plan.

```markdown
# FlowQueue — Distributed, Fault-Tolerant Task Engine

[![CI Build](https://github.com/username/flowqueue/actions/workflows/ci.yml/badge.svg)](https://github.com/username/flowqueue/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

High-throughput background task processor built with Go, Redis Streams, and PostgreSQL (15k tasks/sec, at-least-once delivery, dead-letter routing).

## Live Demo & Architecture
- **Demo**: [https://flowqueue.demo.dev](https://flowqueue.demo.dev)
- **Quickstart**: `docker compose up -d && curl http://localhost:8080/health`
```

## 4. Efficiency, Effectiveness & Creativity
- **Signal-to-Noise Ratio**: Archive or unpin tutorial clones (weather apps, basic CRUD blogs) so recruiters only see high-signal engineering work.
- **Zero-Cost Demos**: Use Vercel, Cloudflare Pages, Fly.io, or embedded terminal recordings (`asciinema`) when live hosting is needed without budget.
- **OSS Leverage**: Target "good first issue" or documentation/test PRs in widely used tools (`gh issue list --repo <org/repo> --label "good first issue"`) to build verifiable external review history.

## 5. Verification Gates & Quality Standards
- **Secret Scan Gate**: Run `gitleaks detect --source .` or `trufflehog git file://.` before promoting any public repository.
- **README Completeness Gate**: Confirm every pinned repo has: Problem Statement, Architecture Diagram, Quickstart Command, Test/CI Badge, and License.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Recommending generic tutorial projects that signal junior-level copy-paste work.
- **Edge Case**: Candidate has only private/NDA work—recommend extracting sanitized, standalone open-source utilities or writing deep technical architecture case studies.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Show Proof, Not Lists**: Highlight 3–5 flagship repos with crisp problem statements, architecture diagrams, live demos/GIFs, tests, and honest metrics over 40 half-finished clones.
- **Recruiter & Staff-Engineer Readiness**: Judge README storytelling, commit hygiene, code modularity, security hygiene, and clear "what I built & learned" framing.
- **Actionable Roadmap**: Convert audit findings into concrete, high-ROI weekly upgrades that visibly raise profile signal.
