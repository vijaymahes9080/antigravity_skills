# SLSA Provenance, OIDC Trusted Publishing & Tag Recovery

## 1. Tokenless OIDC Trusted Publishing (2025–2040 Standard)

Static `NPM_TOKEN` and `PYPI_API_TOKEN` secrets stored in GitHub repository settings are the #1 target in CI supply-chain compromises. Replace them with **short-lived OIDC tokens** scoped to exact repository + workflow filename + environment:

### npm Trusted Publishing + Automatic SLSA Provenance
1. Configure the Trusted Publisher on `npmjs.com` -> Package **Settings > Trusted Publishers > GitHub Actions** (`owner/repo`, workflow file e.g. `release.yml`, optional environment `npm-release`).
2. In `.github/workflows/release.yml`:
   ```yaml
   permissions:
     contents: write
     id-token: write # Required for OIDC + Sigstore SLSA provenance
   steps:
     - uses: actions/checkout@v4
       with: { fetch-depth: 0 }
     - uses: actions/setup-node@v4
       with: { node-version: 22, registry-url: "https://registry.npmjs.org" }
     - run: npm ci && npm test && npm run build
     - uses: changesets/action@v1
       with: { publish: "npx changeset publish" }
       env:
         GITHUB_TOKEN: ${{ secrets.GITHUB_TOKEN }}
   ```
   Modern npm CLI detects GitHub OIDC automatically and publishes a Sigstore-backed SLSA provenance attestation without `NODE_AUTH_TOKEN`. Verify consumers with `npm audit signatures`.

### GitHub Artifact Attestations (`actions/attest-build-provenance`)
For binaries, Docker images, Python wheels, and GitHub Release tarballs, emit verifiable **SLSA v1.0 Build Provenance**:
```yaml
permissions:
  id-token: write
  attestations: write
  contents: read
# After building dist/*.whl or release tarballs:
- uses: actions/attest-build-provenance@v2
  with:
    subject-path: "dist/*"
```
Downstream users verify any downloaded binary offline/online with `gh attestation verify dist/app.tar.gz --owner <org>`.

## 2. Tag Immutability Recovery Matrix

| Situation | Safe Action | Forbidden Action |
| :--- | :--- | :--- |
| Tagged wrong commit **locally only** (never pushed) | `git tag -d v1.4.0 && git tag -a v1.4.0 <good-sha>` | Pushing first and fixing later. |
| Already pushed `v1.4.0` with a broken build | Mark GitHub Release `v1.4.0` as pre-release/yanked, commit fix, and release **`v1.4.1`** | `git push --force origin :refs/tags/v1.4.0` (breaks checksum DBs). |
| Published bad package to npm/PyPI | `npm deprecate pkg@1.4.0 "Broken build; use 1.4.1"` / yank on PyPI, then publish `1.4.1` | Expecting re-used version numbers to work across registries. |
