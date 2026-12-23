---
name: permissioned-github
description: Guidelines for interacting with GitHub and request permissions from the user when commands fail due to restrictions in the agent environment.
---

# Master Permissioned GitHub & Git Operations

## 1. Intended Role & Domain
- **Primary Domain**: Sandboxed GitHub CLI (`gh`) & `git` Remote Operations
- **Target Roles**: Autonomous Coding Agent, Release Engineer
- **Architectural Layer**: Layer 1 (Core Tooling & Permission Governance)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Any `gh` CLI command or remote `git` operation (`clone`, `fetch`, `push`) in a permission-restricted agent environment.
- **Contextual Inferences**: A `gh` or `git` command fails due to missing authorization, requiring an explicit `ask_permission` call.
- **Explicit Exclusions**:
  - Do NOT use `curl` or custom scripts to call GitHub APIs directly.
  - Unsupported operations (not listed in the permission schema) must stop immediately and report to the user.

## 3. Real-Time Execution & Research Workflow
1. **Use Authoritative CLIs Only**:
   - Use `gh` with `-R ORG/REPO` for GitHub issues/PRs.
   - Use `git` for branch operations (`clone`, `fetch`, `push`).
   - **Never** pipe or redirect `gh` output (not supported in this environment).
2. **Permission String Format**:
   `<command-binary>.<action>(<resource_json>)`
   - `org` (mandatory, or `'*'`), `repo` (mandatory, or `'*'`)
   - `pr` (optional, or `'*'`): `read`, `create`, `update`, `approve`, `merge`
   - `issue` (optional, or `'*'`): `read`, `create`, `update`
   - `branch` (mandatory for `git`, or `'*'`): `read` (always `branch: "*"`), `create`, `update`, `delete`
3. **When a Command Fails**:
   - Construct the leanest `<permission-string>` (omit empty fields).
   - Call `ask_permission` with `Action="custom"`, `Target=<permission-string>` (never set `BypassSandbox`).
   - Re-run the original denied command.

## 4. Efficiency, Effectiveness & Creativity
- **Live Repo & Auth Probe**: Run `gh auth status` or `git remote -v` first when diagnosing remote failures so you only request `ask_permission` for the exact failing `org`/`repo`/`branch` tuple.
- **Quick Reference**:
  - Create issue: `gh.create({"org": "myorg", "repo": "myrepo", "issue": "*"})`
  - Comment PR: `gh.update({"org": "myorg", "repo": "myrepo", "pr": "123"})`
  - Approve PR: `gh.approve({"org": "myorg", "repo": "myrepo", "pr": "123"})`
  - Search PRs: `gh.read({"org": "myorg", "repo": "myrepo", "pr": "*"})`
  - Search commits: `git.read({"org": "myorg", "repo": "myrepo", "branch": "*"})` (uses `git.*`, not `gh.*`)
  - Push new branch: `git.create({"org": "myorg", "repo": "myrepo", "branch": "feature/x"})`
  - Push/force-push existing branch: `git.update({"org": "myorg", "repo": "myrepo", "branch": "feature/x"})`
  - Fetch/clone: `git.read({"org": "myorg", "repo": "myrepo", "branch": "*"})`

## 5. Verification Gates & Quality Standards
- Only request permission **after** a command actually fails (never pre-prompt unnecessarily).
- Confirm `gh` / `git` exit code `0` after permission grant.

## 6. Anti-Patterns & Edge Cases
- **Piping `gh` Output**: `gh pr list | grep ...` fails in this environment—run `gh` directly.
- **Populating Unused Fields**: Keep `resource_json` lean; omit `pr`/`issue` when not applicable.

## Master-Level Verification Gates
- **Least-Privilege Gate**: Request only the minimum GitHub scopes/permissions required for the task (read-only before write).
- **Destructive-Action Gate**: Require explicit user confirmation before force-pushing, deleting branches/tags, or modifying repository settings.

## Anti-Patterns to Avoid
- **Blind Force-Push**: Running `git push --force` or overwriting shared history without explicit approval.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Minimum Scope Always**: Request only the exact GitHub token scopes/repo permissions needed for the active task and avoid wildcard admin grants.
- **Verify Before Mutating**: Inspect target repo, branch protection, PR state, and dry-run diffs before pushing, commenting, merging, or tagging.
- **Transparent Audit Trail**: Document every external mutation cleanly so collaborators can review and revert without guesswork.
