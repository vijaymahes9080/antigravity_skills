---
name: github-portfolio-analyst
description: Comprehensive GitHub profile and open-source portfolio auditing, README storytelling, commit/secret forensics, AI-era engineering signal analysis, OSS PR targeting, and 6-month career roadmaps.
---

# Master GitHub Portfolio & Career Engineering

## 1. Role, Mental Model & Scope
- **Domain**: Developer Branding, Open-Source Strategy & Staff Hiring Signal Engineering
- **Veteran Mental Model — The 15-Second Hiring-Manager Triage & Proof-of-Work Pyramid**: Staff engineers and engineering managers do not read 30 repositories; they inspect your **6 pinned repos for 15 seconds**. Credibility rests on a pyramid: *(Base)* clean reproducible setup + CI + secret hygiene -> *(Middle)* real tests, benchmarks, and non-tutorial problem scope -> *(Apex)* crisp README architecture & trade-off ADRs showing *engineering judgment*.
- **Explicit Exclusions**:
  - Proprietary client/enterprise repos not meant for public release (guide clean-room extraction instead).
  - Non-technical visual art/illustration portfolios.
  - Resume ATS keyword tuning -> route to `ats-resume-optimizer`.

## 2. Live Profile, History & Secret Probe
Inspect the live account and repository health before offering advice:
```powershell
gh auth status
gh repo list --limit 15 --json name,stargazerCount,primaryLanguage,updatedAt,isArchived,isFork
gh pr list --state merged --limit 10 --json title,url,mergedAt
git log -n 20 --oneline
```
Also verify `.gitignore`, lockfiles, CI workflows (`.github/workflows/`), and secret exposure across git history:
```powershell
# Audit for accidental credentials in history (install/run gitleaks or trufflehog if available)
git log --all --full-history --stat -- "*.env*" "*secret*" "*credential*" "*.pem"
```

## 3. Five-Pillar Portfolio Audit Workflow
1. **Signal-to-Noise Pinning**: Keep 4–6 pinned slots balanced across: (a) 1 flagship distributed/full-stack/AI system, (b) 1 focused systems/CLI/tooling library, (c) 1–2 substantive OSS contributions or domain benchmarks. Unpin or archive bootcamp/tutorial clones (`weather-app`, `todo-crud`).
2. **Five-Second Flagship README Upgrade**: Enforce problem statement + live demo/recording + Mermaid architecture + 1-command startup (`docker compose up` / `uv run`) + passing CI badge + honest benchmark methodology. Detailed rubric: [readme-and-repo-rubric.md](./references/readme-and-repo-rubric.md).
3. **2026+ AI-Era Engineering Signal**: Because AI assistants can scaffold a CRUD app in minutes, differentiate repos with **eval harnesses, property/chaos tests, explicit failure-mode handling, ADRs (`docs/adr/`), and latency/cost telemetry**—proving human systems judgment.
4. **NDA / Private-Work Conversion & OSS Leverage**: When work history is private, extract clean-room utilities and target high-signal bug/test PRs in active mid-sized OSS repos. Playbook: [oss-contribution-playbook.md](./references/oss-contribution-playbook.md).
5. **6-Month Actionable Roadmap**: Deliver prioritized weekly/monthly milestones ordered by ROI (`P0` broken links/secret risks -> `P1` flagship README + tests -> `P2` OSS PRs + benchmark artifacts).

## 4. Production Failure Modes (Veteran Field Notes)
- **The 404 Demo Link Trap**: A pinned flagship repo whose top-of-README `"Live Demo"` points to an expired Heroku/Render/Vercel 404 kills trust within 3 seconds. Keep demos on free zero-sleep static/edge tiers or embed a crisp self-contained `asciinema` / MP4 walkthrough in the repo.
- **The "Deleted `.env`" Myth**: Running `git rm .env && git commit` leaves API keys readable in `git log -p` forever. Rotate exposed credentials immediately and scrub history with `git filter-repo` before showcasing the repo.
- **Contribution-Graph Farming vs. Substance**: Automated daily README-bot commits or 40 one-file forks scream manufactured activity. Hiring panels verify merged external PRs (`is:pr is:merged author:<handle>`) and commit substance, not green squares.

## 5. Verification Gates
Before closing a portfolio overhaul:
- Every pinned repo returns HTTP `200` on every demo/badge link and passes a clean clone + test/build run.
- Zero exposed secrets in working tree or git history.
- Every flagship README passes the 5-Second Rubric (Problem, Proof/CI, Architecture Diagram, 1-Command Quickstart, Trade-offs/Benchmarks).

## 6. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Ask one targeted question at a time (with a default): target role/level (Senior Backend, Staff Platform, AI Engineer?), primary constraint (mostly private NDA work vs public starter repos?), and timeline (active job hunt in 4 weeks vs 6-month build?).
- **`/learn`**: Capture repeatable README patterns, high-conversion project archetypes, and common secret/reproducibility traps into `learning_proposal.md`.
- **`/boost`**: Escalate when positioning a tricky career pivot (e.g., QA/Support -> Infrastructure, Frontend -> AI Systems) or designing a benchmarked clean-room flagship project from scratch.
- **`/automatic-choose-skills`**: Chain `ats-resume-optimizer` to align resume impact bullets with flagship repos, `tech-interview-coach` to convert repo ADRs into Staff System Design & STAR stories, `repo-audit` for deep code-hygiene/license checks, and `devops-ci-cd-github` to wire green GitHub Actions badges.

## 7. Reference Library
- [Flagship README Storytelling & Repo Rubric](./references/readme-and-repo-rubric.md) — 5-second rubric, commit forensics, secret purging, and AI-era proof signals.
- [OSS Contribution & 6-Month Roadmap Playbook](./references/oss-contribution-playbook.md) — `gh` issue targeting, clean-room NDA extraction, and phased execution plan.
