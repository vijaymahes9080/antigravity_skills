---
name: git-release-prep
description: >-
  Semantic versioning (SemVer 2.0.0), Conventional Commits and Changesets changelog
  generation, clean git branching, merge-conflict resolution, immutable release tagging,
  OIDC Trusted Publishing, and SLSA v1.0 GitHub Artifact Attestations. Use when preparing
  releases, bumping versions across monorepos, or drafting GitHub release notes; do not use
  for non-git projects or ordinary feature edits without release scope.
---

# Git Release & Provenance Engineering

## 1. Mental Model: The Immutable Provenance Chain

A production release is not a zip file and a tag—it is an **auditable, reproducible cryptographic chain**:

$$\text{Clean Bisectable Commits} \longrightarrow \text{Synchronized SemVer + Lockfile} \longrightarrow \text{Immutable Annotated Tag} \longrightarrow \text{OIDC Build + SLSA Attestation}$$

Never treat tags as mutable bookmarks once pushed, never rely on long-lived static `NPM_TOKEN` / `PYPI_API_TOKEN` secrets when OIDC Trusted Publishing exists, and never ship a tarball without verifying what `git archive` or `npm pack --dry-run` actually includes.

See [SLSA Provenance & OIDC Trusted Publishing](references/slsa-provenance-and-trusted-publishing.md) for tokenless npm/PyPI publishing, GitHub `actions/attest-build-provenance`, and post-push tag recovery.

---

## 2. Production Failure Modes (30-Year Release Craft)

1. **Force-Pushing Rewritten Release Tags**: Deleting and re-pushing `v1.4.2` to point at a "quick fix" commit silently poisons downstream caches—Go's `sum.golang.org` checksum DB rejects the mismatch permanently, Cargo/npm mirrors serve stale checksums, and enterprise security scanners flag supply-chain tampering. **Once a tag hits a remote, burn the version number and cut `v1.4.3` instead.**
2. **Squash-Merging Release Branches Breaking `git describe`**: Squashing a release PR or merging without preserving the tagged commit on the release lineage leaves `git describe --tags` reporting ancient tags or `0` commits ahead, breaking auto-versioning tools (`setuptools-scm`, `semantic-release`).
3. **Monorepo Version & Lockfile Skew**: Bumping `package.json` from `1.2.0` to `1.3.0` without regenerating `pnpm-lock.yaml` / `package-lock.json` / `uv.lock` causes `npm ci --frozen-lockfile` failures downstream or ships stale `workspace:*` peer ranges. Always bump via `changeset version` or `uv version` + lockfile sync in the release commit.
4. **Ghost Artifacts & Secret Leakage in Tarballs**: Running `npm publish` or `python -m build` from a dirty working tree without `.npmignore` or `MANIFEST.in` sweeps `.env`, local `.sqlite` test fixtures, or `dist/` build leftovers straight onto public registries. Always run `npm pack --dry-run` or inspect `tar -tzf dist/*.tar.gz` before tagging.
5. **Shallow Clone Tag Blindness in CI**: GitHub Actions `actions/checkout@v4` defaults to `fetch-depth: 1`, causing changelog generators and `git describe --tags` to fail or produce empty release notes. Set `fetch-depth: 0` in release workflows.

---

## 3. Release Execution Workflow

### Step 1: Audit History, Cleanliness & Unreleased Diff
```powershell
git status --short --branch
git fetch --tags origin
$lastTag = git describe --tags --abbrev=0 2>$null
if ($lastTag) {
    Write-Output "Changes since $lastTag :"
    git log "$lastTag..HEAD" --oneline --no-merges
} else {
    git log -n 25 --oneline
}
```
Confirm zero untracked `.env`, keyfiles, or stray debug edits (`git diff --cached --check` to catch conflict markers and whitespace errors).

### Step 2: SemVer Classification & Monorepo Changelog Sync
Classify the release from **actual behavior diff**, not commit-message guesses:
- **MAJOR (`X.0.0`)**: Removed/renamed public APIs, stricter required inputs, wire-format or schema breaks (`BREAKING CHANGE:`).
- **MINOR (`0.Y.0`)**: Backward-compatible new endpoints, CLI flags, or opt-in capabilities (`feat:`).
- **PATCH (`0.0.Z`)**: Bug fixes, dependency security patches, performance gains (`fix:`, `perf:`).

For TypeScript/JS monorepos, consume queued `.changeset/*.md` files with `npx changeset version` so inter-package ranges and `CHANGELOG.md` update atomically.

### Step 3: Conflict Resolution Discipline (During Release Backports/Cherry-Picks)
When resolving `<<<<<<<` / `=======` / `>>>>>>>` conflicts on release branches:
1. Check both sides via `git log -p -n 2 MERGE_HEAD` to understand *why* each branch changed the lines.
2. Preserve invariants from both sides; never blindly run `git checkout --ours/--theirs` on lockfiles—regenerate the lockfile cleanly after resolving manifest dependencies.
3. Re-run the full test suite and `git diff --check` before `git commit`.

### Step 4: Build, Pack Inspection, Annotated Tag & Draft Release
```powershell
# Example dry-run tarball inspection before tagging
if (Test-Path package.json) { npm ci; npm test; npm run build; npm pack --dry-run }
elseif (Test-Path pyproject.toml) { uv sync --frozen; pytest; uv build }

# Create annotated signed tag (never lightweight tag)
git tag -a v1.4.0 -m "Release v1.4.0"
git push origin main --follow-tags
gh release create v1.4.0 --verify-tag --notes-file RELEASE_NOTES.md --draft
```

---

## 4. Verification Gates

- **Cleanliness & Diff Gate**: `git status --porcelain` is empty; `git diff --check` exits `0`.
- **Manifest Parity Gate**: Version string matches identically across root manifest, subpackages, lockfile, and `CHANGELOG.md` heading.
- **Artifact Contents Gate**: `npm pack --dry-run` / `tar -tzf dist/*.tar.gz` contains zero `.env`, `*.pem`, `__pycache__`, or `.git` files.
- **Tag & Release Gate**: Tag is annotated (`git cat-file -t vX.Y.Z` -> `tag`) on a tested commit reachable from `origin/main`; GitHub Release created as `--draft` or verified via CI provenance before promoting to `Latest`.

---

## 5. Interactive Workflow Integration

- **`/grill-me` (Pre-Release Interrogation)**: Before bumping versions or pushing tags, ask one question at a time with defaults: *"Does any PR since the last tag alter public CLI flags, API payloads, or config schemas in a backward-incompatible way requiring a MAJOR bump (default: MINOR if only additive features, PATCH if fixes only)?"*, *"Should the GitHub Release start as a `--draft` for human sign-off or publish immediately via OIDC?"*, and *"Are any sibling packages in a monorepo coupled to this version?"*
- **`/boost` (Deep Release Escalation)**: Escalate to `/boost` when untangling multi-package circular dependencies during a Changesets bump, performing complex `git bisect` regressions across 500+ commits, or migrating legacy secret-based pipelines to SLSA v1.0 OIDC Trusted Publishing.
- **`/learn` (Incident-to-Rule Capture)**: Whenever a release slips out with a missing asset, broken lockfile, or un-ignored test fixture, record the exact pre-pack check via `/learn` directly into the repo's release script or `.github/workflows/release.yml`.
- **`/automatic-choose-skills` (Cross-Domain Handoffs)**: Route sandboxed `gh` / `git` remote permission requests to `permissioned-github`, GitHub Actions workflow YAML authoring to `devops-ci-cd-github`, open-source README/changelog storytelling to `github-portfolio-analyst`, and security vulnerability audits prior to release to `appsec-owasp-audit`.
