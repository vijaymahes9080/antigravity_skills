---
name: devops-ci-cd-github
description: Production GitHub Actions CI/CD workflows, reusable workflows, matrix builds, automated test & lint gates, container publishing, and zero-downtime deployment pipelines.
---

# Master GitHub Actions CI/CD Engineering

## 1. Intended Role & Domain
- **Primary Domain**: DevOps, CI/CD & Release Automation
- **Target Roles**: DevOps Engineer, CI/CD Automation Engineer, Release Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"github actions"`, `"ci cd pipeline"`, `"automated testing workflow"`, `"matrix build"`, `"publish docker image"`, `"continuous integration"`, `"github workflow"`.
- **Contextual Inferences**: Repositories needing automated PR validation, lint/type-check gates, build artifacts, or container publishing.
- **Chained Predecessors**: `task-decomposition`, `git-release-prep`.
- **Explicit Exclusions**:
  - Repositories explicitly standardized on GitLab CI, Jenkins, or CircleCI without GitHub Actions.
  - Local-only manual edits with no CI/CD scope.

## 3. Real-Time Execution & Research Workflow
1. **Live Workflow, Runner & Lockfile Inspection**:
   - Use `search_web` to verify latest GitHub Actions runner images (`ubuntu-24.04` / `ubuntu-latest`) and pinned commit SHAs for `actions/checkout`, `actions/setup-node`, etc.
   ```bash
   ls -la .github/workflows/ 2>/dev/null || echo "No workflows found"
   gh run list --limit 5
   ```
2. **Least-Privilege & Trigger Scoping**:
   - Scope `on:` triggers to target branches (`main`, `release/*`) and `paths-ignore: ['**.md']` to save runner minutes.
   - Set top-level `permissions: contents: read` and elevate only per-job where needed (e.g., `packages: write` for GHCR).
3. **Deterministic Caching & Matrix Strategy**:
   - Cache dependencies keyed on lockfile hashes (`package-lock.json`, `uv.lock`, `Cargo.lock`) with a manual version prefix (`v1-`).
   - Run fail-fast lint, type-check, and unit test gates before expensive Docker builds.
4. **Supply-Chain-Hardened Actions**:
   - Pin third-party actions to full-length commit SHAs with version comments.

```yaml
name: CI Pipeline
on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

permissions:
  contents: read

jobs:
  test:
    name: Lint, Typecheck & Test
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@b4ffde65f46336ab88eb53be808477a3936bae11 # v4.1.1
      - uses: actions/setup-node@60edb5dd545a775178f5252478332d7967a14e9d # v4.0.2
        with:
          node-version: 22
          cache: 'npm'
      - run: npm ci
      - run: npm run lint && npx tsc --noEmit
      - run: npm test -- --coverage
```

## 4. Efficiency, Effectiveness & Creativity
- **Concurrency Cancellation**: Add `concurrency: { group: "${{ github.workflow }}-${{ github.ref }}", cancel-in-progress: true }` on PRs to abort stale runs immediately.
- **OIDC Keyless Auth**: Use `id-token: write` with cloud OIDC (AWS/GCP/Azure) instead of long-lived static secrets.
- **Path-Filtered Matrix**: Use `dorny/paths-filter` or `paths:` triggers in monorepos so a docs or frontend change never triggers a 20-minute backend/Docker build.

## 5. Verification Gates & Quality Standards
- **Workflow Lint Gate**:
  ```bash
  actionlint .github/workflows/*.yml
  ```
  Verify zero syntax errors, pinned action SHAs, and zero hardcoded secrets.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Using mutable `@v4` or `@main` tags for third-party actions in security-sensitive repos.
- **Anti-Pattern**: Hardcoding tokens or secrets in workflow YAML instead of `${{ secrets.SECRET_NAME }}`.
- **Edge Case**: Stale or corrupted dependency cache—include a `v1-` prefix in cache keys so maintainers can bust caches without changing lockfiles.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Fast, Deterministic, Least-Privilege**: Pin third-party Actions to full commit SHAs, grant minimal `permissions:`, cache intelligently, parallelize independent jobs, and cancel superseded PR runs.
- **Zero-Downtime Delivery**: Automate progressive rollouts, health gates, and one-click rollback—shipping fast means making recovery boring.
- **Reusable Golden Workflows**: Extract shared CI templates across repos so security/lint/test upgrades propagate once.
