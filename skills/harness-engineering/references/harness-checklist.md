# Harness Engineering Reference Checklist

Use this reference to configure stack-appropriate harnesses without over-engineering.

## Stack-Specific Harness Tooling

| Stack | Build / Package | Test Runner | Lint / Format | Security / Audit |
| :--- | :--- | :--- | :--- | :--- |
| **Python / FastAPI** | `uv` / `pip` / `pyproject.toml` | `pytest` | `ruff` / `mypy` | `pip-audit` / `bandit` |
| **JS / TS / React / Next.js** | `npm` / `pnpm` / `vite` / `next` | `vitest` / `jest` / `playwright` | `eslint` / `prettier` / `tsc --noEmit` | `npm audit` |
| **Flutter / Dart** | `flutter pub get` / `flutter build` | `flutter test` | `dart analyze` / `dart format` | `dart pub outdated` |
| **Java / Android** | `gradle` / `maven` | `junit` / `./gradlew test` | `checkstyle` / `ktlint` | OWASP Dependency-Check |
| **PostgreSQL / Supabase** | Migrations (`supabase db` / `alembic`) | Schema & integration tests | SQLFluff | RLS & least-privilege audit |
| **Docker / CI-CD** | Multi-stage `Dockerfile` | Container health & smoke tests | `hadolint` | `trivy` / non-root user |
| **AI / RAG / MCP / LLM** | Schema & prompt versioning | Eval suites & tool-call tests | JSON Schema / Pydantic validation | Prompt-injection & secret checks |
