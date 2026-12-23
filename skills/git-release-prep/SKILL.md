---
name: git-release-prep
description: Semantic versioning, changelog generation, clean git branching, PR reviews, merge conflict resolution, and release tagging. Use when preparing releases, managing git branches, or writing release notes.
---

# Master Git Workflow & Release Preparation

## 1. Intended Role & Domain
- **Primary Domain**: Software Development, Version Control & Release Engineering
- **Target Roles**: Release Manager, DevOps Engineer, Git Specialist
- **Architectural Layer**: Layer 1 (Core Engineering Foundations)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "prepare release", "create release notes", "generate changelog", "resolve git conflict", "git workflow", "version bump", "tag release".
- **Contextual Inferences**: Milestone completion, merging feature branches into main/release branches.
- **Explicit Exclusions**:
  - Repositories without git version control.
  - Simple local code edits with no git release context.

## 3. Real-Time Execution & Research Workflow

### Step 1: Working Tree & History Inspection
```powershell
git status -s
git branch -vv
$lastTag = git describe --tags --abbrev=0 2>$null
if ($lastTag) { git log "$lastTag..HEAD" --oneline } else { git log -n 20 --oneline }
```

### Step 2: Semantic Version Calculation (SemVer 2.0.0)
Determine increment: **Major** (breaking changes), **Minor** (backward-compatible features), **Patch** (bug fixes).

### Step 3: Changelog & Manifest Synchronization
- Parse Conventional Commits (`feat:`, `fix:`, `perf:`, `docs:`, `refactor:`, `BREAKING CHANGE:`) into categorized `CHANGELOG.md` sections.
- Bump version strings synchronously across manifests (`package.json`, `pyproject.toml`, `Cargo.toml`) and lockfiles.

### Step 4: Build, Tag & GitHub Release Verification
```powershell
# Verify build before tagging
if (Test-Path package.json) { npm run build }
elseif (Test-Path pyproject.toml) { python -m build }
elseif (Test-Path Cargo.toml) { cargo build --release }
```
- Review staged diff to ensure zero `.env`, private keys, or build artifacts (`dist/`, `build/`, `*.pyc`) are staged.
- If publishing to GitHub, draft or create the release via `gh release create vX.Y.Z --notes-file RELEASE_NOTES.md --draft`.

## 4. Efficiency, Effectiveness & Creativity
- **Automated Conventional Changelog**: Group commits by prefix (`feat` -> Features, `fix` -> Bug Fixes, `perf` -> Performance) and link PR/issue numbers automatically.
- **Conflict Resolution Protocol**: Inspect `<<<<<<<` / `=======` / `>>>>>>>` markers, preserve both intents, and run the full test suite before staging.

## 5. Verification Gates & Quality Standards
- [ ] Working tree clean (or only intended release files staged).
- [ ] All manifests and lockfiles bumped to the exact same SemVer string.
- [ ] Release build succeeds and test suite passes.
- [ ] Tag syntax verified (`git tag --list "v*"`).

## 6. Anti-Patterns & Edge Cases
- **Force-Pushing Protected Branches**: Never run `git push --force` to `main`/`master`.
- **Accidental Tag on Wrong Commit**: Delete local tag (`git tag -d vX.Y.Z`) and re-tag the correct commit before pushing.
- **Secret Leakage**: Never commit `.env` or credentials in release commits.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Atomic, Bisectable History**: Keep commits focused and well-scoped so `git bisect` and selective reverts stay painless years later.
- **Honest Changelogs & SemVer**: Group breaking changes, features, and fixes clearly from real diff history—never ship mysterious version bumps.
- **Safety Checks Before Push**: Verify clean diff (`git status`), passing tests/validators, no leaked secrets, and explicit branch/tag targets before publishing.
