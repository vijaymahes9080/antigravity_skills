---
name: docker-containerization
description: Master production containerization, multi-stage Dockerfiles, minimal distroless/alpine images, non-root security hardening, zero-host-dependency packaging, Docker Compose orchestration, and container health checks.
---

# Master Docker Containerization & Deployable Packaging

## 1. Intended Role & Domain
- **Primary Domain**: Cloud Engineering, DevOps & OCI Application Packaging
- **Target Roles**: Cloud Engineer, DevOps Engineer, Platform Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)
- **Supported Invocations**: `/docker-containerization`, `/task-deployable-dockerize`, `/docker`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"dockerfile"`, `"docker containerization"`, `"docker compose"`, `"multi-stage build"`, `"distroless"`, `"container hardening"`, `"dockerize app"`, `"make project deployable"`.
- **Contextual Inferences**: Converting source repos into reproducible, zero-host-dependency OCI images or multi-service Compose stacks.
- **Explicit Exclusions**:
  - Bare-metal microcontroller firmware without container runtimes.
  - Standalone client-only GUI apps without server hosting.

## 3. Real-Time Execution & Research Workflow
1. **Discover Entry Points & Env Vars**:
   ```bash
   cat package.json 2>/dev/null || cat pyproject.toml 2>/dev/null || cat Cargo.toml 2>/dev/null
   rg -o "(process\.env\.[A-Z0-9_]+|os\.environ\.get\(['\"][A-Z0-9_]+['\"]\))"
   ```
2. **Generate Strict `.dockerignore`**:
   - Exclude `.git`, `node_modules`, `__pycache__`, `venv`, `.env*` (`!*.example`), `dist`, `target`, `*.log`.
3. **Author Cache-Optimized Multi-Stage `Dockerfile`**:
   - Order layers from least-frequently changed (manifests) to most-frequently changed (source).
   - Use `gcr.io/distroless` or `slim`/`alpine` for the runner stage with `USER nonroot:nonroot` (or `USER 10001`) and `CMD ["exec", "arg"]` for proper `SIGTERM` handling:
   ```dockerfile
   FROM node:22-bookworm-slim AS builder
   WORKDIR /app
   COPY package*.json ./
   RUN npm ci
   COPY . .
   RUN npm run build && npm prune --production

   FROM gcr.io/distroless/nodejs22-debian12
   WORKDIR /app
   COPY --from=builder /app/node_modules ./node_modules
   COPY --from=builder /app/dist ./dist
   COPY --from=builder /app/package.json ./package.json
   USER nonroot:nonroot
   EXPOSE 3000
   ENV NODE_ENV=production
   CMD ["dist/index.js"]
   ```
4. **Orchestrate with `docker-compose.yml` & `.env.example`**:
   - Wire backing services (Postgres, Redis) with `healthcheck` and `depends_on: { condition: service_healthy }`.

## 4. Efficiency, Effectiveness & Creativity
- **Buildx Secret Mounts**: Use `RUN --mount=type=secret,id=npmrc` during build instead of `ARG` or `ENV` so secrets never persist in image layers.
- **Read-Only Root FS**: Run containers with `--read-only` and a writable `/tmp` tmpfs where possible.
- **Live Base Image & CVE Check**: Use `search_web` to verify current LTS distroless/alpine base tags and check `trivy image` for zero `CRITICAL` CVEs before finalizing.

## 5. Verification Gates & Quality Standards
- Build, run, health-check, and scan:
  ```bash
  docker build -t deployable-app:local .
  docker run -d --name test-run -p 8080:3000 deployable-app:local
  curl -f http://localhost:8080/health || curl -f http://localhost:8080/
  docker stop test-run && docker rm test-run
  trivy image --severity HIGH,CRITICAL deployable-app:local || true
  ```

## 6. Anti-Patterns & Edge Cases
- **Running as `root`**: Never ship production containers without an explicit non-root `USER`.
- **Shell-Form `CMD`**: `CMD npm start` spawns `/bin/sh -c` as PID 1 and swallows `SIGTERM`; always use exec-form `CMD ["node", "dist/index.js"]`.
- **Baking `.env` into Image**: Never `COPY .env .`—inject runtime config via environment or secrets.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Small, Immutable, Non-Root**: Multi-stage builds, pinned base digests, minimal distroless/alpine runtime images, explicit non-root UID, and read-only root filesystems where possible.
- **Layer & Build Hygiene**: Order layers from least-to-most volatile for instant cache hits, use `.dockerignore` aggressively, and never bake secrets into layers or `ENV`.
- **Graceful Runtime**: Handle `SIGTERM`, define accurate health/readiness probes, and run as PID 1 safely (tini/init) so rolling deploys never drop in-flight requests.
