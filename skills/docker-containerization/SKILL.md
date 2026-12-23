---
name: docker-containerization
description: Production container engineering with Docker BuildKit, multi-stage distroless/rootless builds, PID-1 signal & zombie hygiene, Buildx SBOM & SLSA provenance attestations, read-only rootfs hardening, and Docker Compose orchestration.
---

# Production Container Engineering, BuildKit & Distroless Hardening

A container that "works locally" as `root` with a shell-form `CMD` and baked `.env` variables turns into a silent production outage under Kubernetes rolling deploys and a trivial privilege-escalation target. Ship immutable, non-root, distroless OCI artifacts with cryptographic SBOM + SLSA provenance attestations and deterministic `PID 1` signal handling.

## 1. Activation Triggers, Invocations & Cross-Skill Routing
- **Supported Invocations**: `/docker-containerization`, `/task-deployable-dockerize`, `/docker`
- **Engage when**: Writing multi-stage `Dockerfile`s, hardening existing images to non-root/distroless, configuring BuildKit secret/cache mounts, attaching SBOM/SLSA attestations, or wiring multi-service `docker-compose.yml` stacks.
- **Hand off via `/automatic-choose-skills`**:
  - GitHub Actions registry push, Cosign keyless signing & OIDC auth -> `devops-ci-cd-github`
  - Kubernetes Pod Security Standards, IRSA & OpenBao injection -> `cloud-security-hardening`
  - SAST/CVE scanning of application source code -> `cybersecurity-sast-vulnerability-scan`
  - Prometheus/OTel metrics & graceful-drain SLO verification -> `site-reliability-sre`
- **Exclude**: Bare-metal microcontroller firmware without container runtimes, or standalone desktop GUI apps with no server/daemon workload.

## 2. Production War Stories & Failure Modes
- **Shell-Form `CMD` Swallowing `SIGTERM` on Rolling Deploys**: Shipping `CMD npm start` spawns `/bin/sh -c "npm start"` as `PID 1`. Because `/bin/sh` does not forward `SIGTERM` to child processes, every Kubernetes pod termination hung for 30 seconds until `SIGKILL` severed active checkout connections with `502 Bad Gateway`. Always use exec-form `ENTRYPOINT`/`CMD` (or `tini` when spawning sub-processes) so `SIGTERM` hits the app immediately.
- **Zombie Process Table Exhaustion**: A Python PDF-worker container spawned `chromium`/`ffmpeg` subprocesses via `os.system` without reaping children; because `PID 1` lacked a zombie reaper, thousands of `<defunct>` processes accumulated until `fork()` hit `Resource temporarily unavailable` (`EAGAIN`). Use `tini` (`--init`) or explicit `waitpid` reaping whenever a container spawns child processes.
- **Build-Time `ARG NPM_TOKEN` Surviving in `docker history`**: Passing private registry tokens via `ARG` or `ENV` embeds cleartext secrets permanently in layer metadata (`docker history --no-trunc`). Always inject build credentials through BuildKit secret mounts (`RUN --mount=type=secret,id=npmrc`) so secrets vanish before the layer commits.

## 3. Core Mental Model: Minimal Attack-Surface & PID-1 Contract
Treat every OCI image as a strict two-part contract:
1. **Build-vs-Runtime Separation**: Heavy compilers, `curl`, `bash`, and package managers stay inside disposable builder stages; the runtime layer ships *only* the compiled binary/runtime, CA certs, non-root UID (`65532:65532`), and read-only rootfs compatibility.
2. **Signal & Lifecycle Determinism**: `PID 1` must receive `SIGTERM`, stop accepting new work, drain in-flight requests inside `stop_grace_period`, and reap any child processes.

## 4. Real-Time Build, Attestation & Hardening Workflow

### Step 1: Discover Runtime Entrypoints, Ports & Secret Surface
```bash
cat package.json 2>/dev/null || cat pyproject.toml 2>/dev/null || cat go.mod 2>/dev/null
rg -n "(process\.env\.[A-Z0-9_]+|os\.(environ|getenv))" src/
```
Author a strict `.dockerignore` excluding `.git`, `node_modules`, `.venv`, `__pycache__`, `.env*` (`!.env.example`), `dist`, `target`, and `*.log` so build contexts stay lean and leak-free.

### Step 2: Author Cache-Optimized Multi-Stage Distroless `Dockerfile`
Order instructions from least volatile (lockfiles) to most volatile (app source), pin base image digests/tags, and run as explicit non-root:
```dockerfile
# syntax=docker/dockerfile:1.9
FROM node:22-bookworm-slim AS builder
WORKDIR /app
COPY package*.json ./
RUN --mount=type=cache,target=/root/.npm npm ci
COPY tsconfig.json ./
COPY src ./src
RUN npm run build && npm prune --omit=dev

FROM gcr.io/distroless/nodejs22-debian12:nonroot
WORKDIR /app
COPY --from=builder --chown=65532:65532 /app/node_modules ./node_modules
COPY --from=builder --chown=65532:65532 /app/dist ./dist
COPY --from=builder --chown=65532:65532 /app/package.json ./package.json
USER 65532:65532
EXPOSE 3000
ENV NODE_ENV=production
CMD ["dist/index.js"]
```

### Step 3: Build with Native SBOM + SLSA Provenance Attestations
Use a `docker-container` Buildx builder to embed SPDX SBOM and SLSA provenance (`mode=max`) directly into the OCI manifest; see [BuildKit Caching, SBOM & Attestations](references/buildkit-sbom-and-attestations.md).

### Step 4: Harden Compose & Runtime Execution
Configure `read_only: true`, `cap_drop: [ALL]`, `tmpfs: [/tmp]`, and service `healthcheck` gates per [Runtime Hardening & PID-1 Hygiene](references/runtime-hardening-and-pid1.md). Check current LTS distroless/Chainguard base tags via `search_web` before pinning.

## 5. Deep Reference Guides
- [BuildKit Caching, SBOM & Attestations](references/buildkit-sbom-and-attestations.md) — `docker-container` Buildx driver setup, `--mount=type=secret`/`cache` patterns for Node/Python/Go/Rust, `--sbom=true` + `--provenance=mode=max`, and `imagetools` verification.
- [Runtime Hardening & PID-1 Hygiene](references/runtime-hardening-and-pid1.md) — `tini` vs exec-form `CMD`, graceful `SIGTERM` drain testing, `--read-only` rootfs tmpfs sizing, and production `docker-compose.yml` healthchecks.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`)
- **`/grill-me` (Pre-Containerization Interrogation)**: Ask one question at a time with a recommended default: (1) runtime base tier (`distroless:nonroot` vs `alpine` vs Chainguard Wolfi)? (2) subprocess spawning need (exec-form single process vs `tini` PID-1 reaper)? (3) filesystem mutability (`--read-only` + `/tmp` tmpfs vs mounted persistent volume)? (4) attestation requirement (SPDX SBOM + SLSA provenance push vs local build only)?
- **`/boost` (Deep Build/Runtime Escalation)**: Trigger `/boost` when debugging cross-arch QEMU/Buildx `linux/arm64` native compilation bottlenecks, glibc-vs-musl DNS/NSS resolution crashes in Alpine, or multi-service Compose startup deadlocks.
- **`/learn` (Post-Incident Container Capture)**: Whenever a container bloats (>500MB), drops `SIGTERM`, or breaks under `--read-only`, capture the exact base-image/mount fix into the project's `Dockerfile` template and `.dockerignore` checklist.

## 7. Verification Gates & 2026–2040 Invariants
- **Verification Gate**:
  ```bash
  docker build -t app:verify .
  docker run -d --name verify-c --read-only --tmpfs /tmp --cap-drop ALL -p 18080:3000 app:verify
  curl -sf http://localhost:18080/health && docker stop -t 5 verify-c && docker rm verify-c
  trivy image --severity HIGH,CRITICAL --exit-code 1 app:verify
  ```
  Confirm `docker inspect -f '{{.Config.User}}' app:verify` is non-root (`65532:65532` / `nonroot`) and `docker history app:verify` shows zero secrets.
- **2026–2040 Invariants**: Distroless/Wolfi zero-CVE minimal bases, BuildKit native SBOM + SLSA provenance attestations, rootless execution, and `--read-only` root filesystems are non-negotiable baseline hygiene for every OCI artifact.
