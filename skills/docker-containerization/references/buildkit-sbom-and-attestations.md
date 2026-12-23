# BuildKit Caching, Secret Mounts, SBOM & SLSA Attestations

## 1. Buildx Builder Setup & Attestation Push
The default legacy `docker` driver cannot attach multi-platform OCI index attestations. Create a `docker-container` driver once:

```bash
docker buildx create --name prod-builder --driver docker-container --use
docker buildx inspect --bootstrap

# Build, attach SPDX SBOM + SLSA provenance (mode=max), and push
docker buildx build \
  --platform linux/amd64,linux/arm64 \
  --sbom=true \
  --provenance=mode=max \
  --tag ghcr.io/my-org/payments-api:1.4.0 \
  --push .
```

### Verify Attached Attestations Without Pulling Full Image Layers
```bash
docker buildx imagetools inspect ghcr.io/my-org/payments-api:1.4.0 --format "{{json .SBOM.SPDX}}" | jq '.packages | length'
docker buildx imagetools inspect ghcr.io/my-org/payments-api:1.4.0 --format "{{json .Provenance.SLSA}}"
```

## 2. BuildKit Secret Mounts (Zero Layer Leakage)
Never pass private tokens via `ARG` or `ENV`. Mount them ephemerally for a single `RUN` step:

```dockerfile
# syntax=docker/dockerfile:1.9
FROM python:3.12-slim AS builder
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=secret,id=netrc,target=/root/.netrc \
    uv sync --frozen --no-dev --no-install-project
```
Invoke with:
```bash
docker buildx build --secret id=netrc,src=$HOME/.netrc -t private-py-app:1.0 .
```

## 3. Language-Specific Minimal Runtime Bases
- **Go / Rust static binaries**: `FROM gcr.io/distroless/static-debian12:nonroot` (~2MB; zero shell, zero libc). Compile with `CGO_ENABLED=0` (Go) or `x86_64-unknown-linux-musl` (Rust).
- **Python (non-CGO / standard wheels)**: `python:3.12-slim` or Chainguard `cgr.dev/chainguard/python:latest` with virtual-env copied from builder (`PATH="/app/.venv/bin:$PATH"`), `USER 65532:65532`.
- **Node.js**: `gcr.io/distroless/nodejs22-debian12:nonroot` with `npm prune --omit=dev`.
- **Java 21/25**: `gcr.io/distroless/java21-debian12:nonroot` paired with `jlink` custom runtime image.
