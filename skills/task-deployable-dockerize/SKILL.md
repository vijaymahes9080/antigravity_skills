---
name: task-deployable-dockerize
description: Convert an existing arbitrary software project into a self-contained, reproducible, and deployable Dockerized application with zero host dependency requirements. [Consolidated Master Skill: docker-containerization]
---

# Master Deployable Containerization Engineering

> [!NOTE]
> **Consolidated Master Workflow**: This skill is the project-to-container alias for [docker-containerization](../docker-containerization/SKILL.md). All multi-stage container builds, `.dockerignore` generation, and non-root security hardening are executed through the master `docker-containerization` engine.

## 1. Intended Role & Domain
- **Primary Domain**: DevOps, Containerization & Reproducible Packaging
- **Target Roles**: Platform Engineer, DevOps Engineer, Backend Engineer
- **Architectural Layer**: Runtime & Infrastructure Packaging
- **Supported Invocations**: `/task-deployable-dockerize`, `/docker-containerization`, `/docker`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "dockerize this project", "create Dockerfile", "containerize app", "make deployable with Docker".
- **Contextual Inferences**: Projects lacking a `Dockerfile` or `docker-compose.yml` that need reproducible local or cloud deployment.
- **Explicit Exclusions**:
  - Do **NOT** use for GitHub Actions CI/CD pipeline YAML -> use `/devops-ci-cd-github`.
  - Do **NOT** use for cloud IAM/VPC hardening -> use `/cloud-security-hardening`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Runtime, Tooling & Entry Point Discovery
Probe local Docker capabilities and inspect manifests (`package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`) to determine runtime version, build command, start command, and required environment variables:
```bash
docker version --format '{{.Server.Version}}' 2>$null; docker compose version 2>$null
```
- **Live Base Image Check**: Use `search_web` to confirm the latest maintained Alpine/Slim/Distroless base image tags and security advisories for the target runtime.

### Step 2 - `.dockerignore` Generation
Prevent build context bloat and secret leaks:
```dockerignore
.git
node_modules
dist
build
.venv
__pycache__
.env*
*.log
```

### Step 3 - Multi-Stage `Dockerfile` Construction
- **Builder Stage**: Install dependencies, compile/bundle assets, and prune devDependencies.
- **Runtime Stage**: Use minimal base (`node:22-alpine`, `python:3.12-slim`, or `gcr.io/distroless/...`), copy only built artifacts, set a **non-root `USER`**, and define `HEALTHCHECK` + `EXPOSE`.

### Step 4 - Local Build & Smoke Verification
```bash
docker build -t app:local .
docker run --rm -d -p 8080:8080 --name app-smoke app:local
# Verify health endpoint, then clean up
docker stop app-smoke
```

## 4. Efficiency, Effectiveness & Creativity
- **Layer Caching Order**: Copy lockfiles (`package-lock.json`, `requirements.txt`) and run `npm ci` / `pip install` *before* copying `src/` so code edits don't bust dependency caches.
- **Zero-Host-Dependency**: Ensure all native build tools (`gcc`, `python3`, `make`) stay in the builder stage and never bloat the runtime image.

## 5. Verification Gates & Quality Standards
- **Clean Build**: `docker build` exits `0` with no missing-file errors.
- **Non-Root Execution**: `docker run --rm app:local whoami` does not return `root`.
- **Healthcheck Passing**: Container reaches `healthy` status and serves traffic on the exposed port.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Baking `.env` Secrets**: Never `COPY .env` into the image; pass secrets at runtime via `--env-file` or orchestrator secrets.
- **Anti-Pattern — `latest` Base Tags**: Always pin major/minor versions (e.g., `node:22-alpine`) for reproducible builds.
- **Edge Case — PID 1 Signal Handling**: Use exec-form `CMD ["node", "dist/index.js"]` (not shell form) so `SIGTERM` triggers graceful shutdown.
