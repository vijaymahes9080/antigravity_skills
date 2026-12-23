# Flagship README Storytelling & 15-Second Recruiter Rubric

Engineering managers and Staff reviewers spend 10–15 seconds deciding whether a repository reflects real production judgment or a weekend tutorial clone.

## 1. The Five-Second Flagship README Structure

| Order | Section | What Passes Staff Review | Instant Credibility Killer |
|---|---|---|---|
| 1 | **One-Sentence Problem + Scope** | Concrete system & bounded claim (`"At-least-once task engine in Go + Redis Streams with dead-letter recovery"`) | Buzzword soup (`"Next-gen AI-powered revolutionary platform"`) |
| 2 | **Proof Bar** | Live demo URL (or 20s asciinema/MP4 demo) + CI status badge + license | Broken `vercel.app` 404 link or dead image badge |
| 3 | **Architecture & Trade-Offs** | Clean Mermaid/SVG data-flow diagram + 3 bullet trade-offs (*why* Redis Streams vs Kafka; *why* SQLite vs Postgres) | Raw folder tree pasted from `tree` with zero explanation |
| 4 | **One-Command Reproducible Quickstart** | `docker compose up -d && pytest` or `make dev` with pinned versions & `.env.example` | 14 manual setup steps or hardcoded `/Users/alex/...` paths |
| 5 | **Honest Benchmarks & Failure Modes** | Test methodology, machine specs, p50/p95/p99 numbers, and known limits | Uncited `"100x faster"` claims without hardware or input size |

## 2. Repository Hygiene & Red-Flag Checklist

- **Commit Forensics**: Avoid clusters of `"fix"`, `"wip"`, `"update"`, `"asdf"` commits or 1-commit mega-dumps (`"Initial commit"` containing 18,000 lines—looks copy-pasted). Coach candidates to squash WIP noise locally and write intent-focused commits (`feat(queue): add exponential backoff jitter on DLQ retry`).
- **Secret Leak Recovery**: Deleting `.env` in a later commit leaves credentials forever in `git log -p`. Require full history purge (`git filter-repo --invert-paths --path .env`) + immediate key rotation before making any repo public.
- **Reproducibility Guard**: Every repository needs pinned lockfiles (`uv.lock`, `package-lock.json`, `pnpm-lock.yaml`, `go.sum`), a `.env.example` with non-secret defaults, and CI running on `pull_request`/`push` (`.github/workflows/ci.yml`).
- **AI-Era Differentiation (2026+)**: Anyone can generate CRUD boilerplate in 90 seconds. Staff reviewers look for **eval suites, property-based/chaos tests, load-test harnesses, ADRs (`docs/adr/`), and observability hooks** proving the author verified edge cases rather than blindly accepting LLM output.
