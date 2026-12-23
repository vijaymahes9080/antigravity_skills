# Supply-Chain Hardening, OIDC Federation & SLSA v1.0 Attestations

## 1. Non-Negotiable Action Hygiene Checklist
- `permissions: contents: read` at workflow root; elevate only at job level.
- `persist-credentials: false` on `actions/checkout` unless the job pushes commits/tags.
- Never interpolate `${{ github.event.* }}` directly inside `run:` — bind via `env:` first.
- Set `timeout-minutes` on every job to stop hung processes from exhausting runner quotas.
- Pin third-party actions to 40-char commit SHAs with trailing `# vX.Y.Z` comments for Renovate/Dependabot updates.

## 2. OIDC Keyless Cloud Auth Pattern
- Restrict trust policies tightly to `sub`: `repo:<org>/<repo>:environment:<prod>` (never `repo:<org>/*:*`).
- Request `id-token: write` only in the exact deploy job that exchanges the JWT.
- Eliminate static long-lived `AWS_SECRET_ACCESS_KEY` / service-account JSON secrets wherever federation is supported.

## 3. Immutable Digest Promotion & Provenance
1. Build container/artifact once in CI → push by immutable `sha256` digest.
2. Generate SBOM + SLSA provenance via `actions/attest-build-provenance`.
3. Verify attestation (`gh attestation verify`) before promoting the *exact same digest* from staging to production.
