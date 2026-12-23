---
name: permissioned-github
description: >-
  Execute GitHub CLI (gh) and remote git operations safely inside sandboxed or
  permission-restricted agent environments using least-privilege ask_permission escalation.
  Covers pipe-free gh --json/--jq queries, fine-grained branch/PR/issue scoping, branch
  protection verification, and force-push blast-radius hygiene. Do not use curl or ad-hoc
  HTTP scripts to bypass GitHub CLI boundaries.
---

# Permissioned GitHub & Remote Git Governance

## 1. Mental Model: Fail-Closed Capability Escalation

In sandboxed agent runtimes, GitHub access operates on **just-in-time least-privilege**:

$$\text{Local/Read Probe} \xrightarrow{\text{Only on Denial}} \text{Minimal }(binary, action, org/repo/resource)\text{ Tuple} \xrightarrow{\text{ask\_permission}} \text{Verified Retry}$$

Never pre-request wildcard permissions (`*`) speculatively, never bundle write permissions into read tasks, and never wrap `gh` in `curl` or shell pipelines that defeat command auditing.

See [Permission Tuple Catalog & Pipe-Free `gh` Recipes](references/gh-cli-permission-and-jq-patterns.md) for exact `ask_permission` strings, `--json`/`--jq` filtering without pipes, and branch-protection checks.

---

## 2. Production Failure Modes (Sandboxed Git/GitHub Craft)

1. **Shell Pipe & Redirection Failure**: Running `gh pr list | grep fix` or `gh api ... > out.json` fails immediately in restricted `gh` runners where pipes/redirections are disallowed. Use `gh`'s built-in `--json fields --jq 'expr'` flags and `--output` / structured parsing instead of shell pipes.
2. **Over-Scoped Wildcard Permission Creep**: Requesting `git.update({"org": "*", "repo": "*", "branch": "*"})` to push one fix branch exposes unrelated production branches (`main`, `release/*`) to unintended mutation. Always pin exact `org`, `repo`, and `branch` (reserving `branch: "*"` strictly for `git.read`, as required by the schema).
3. **Confusing `git.*` vs. `gh.*` Capability Boundaries**: Commit searches (`git log`, `git fetch`, `git ls-remote`) and branch pushes travel over `git.*`, whereas PR/Issue/Release metadata travels over `gh.*`. Requesting `gh.read` for a `git fetch` denial leaves the command blocked.
4. **Embedded Credentials in Remote URLs**: Running `git remote -v` or pushing to `https://ghp_xxx@github.com/...` risks echoing raw PATs into terminal logs or `.git/config`. Use credential helpers (`gh auth setup-git`), SSH keys, or short-lived GitHub App installation tokens—never inline tokens in remote URLs.
5. **Blind Force-Push Over Shared History**: Using `git push --force` instead of `git push --force-with-lease` on a collaborative PR overwrites teammate commits silently. Even `--force-with-lease` requires explicit user confirmation when modifying shared or protected branches.

---

## 3. Execution & Escalation Protocol

### Step 1: Authoritative CLI First (No `curl`, No Pipes)
- Use `gh` with explicit `-R ORG/REPO` for Issues, Pull Requests, Checks, and Releases.
- Use `git` for `clone`, `fetch`, `pull`, `push`, and commit history.
- If an operation is unsupported by the permission schema (e.g., org billing settings, repo deletion, webhook secret rotation), **stop immediately** and report the boundary to the user.

### Step 2: Construct Lean Permission Strings (Only After Denial)
Format: `<command-binary>.<action>(<resource_json>)`
- `org` (mandatory string or `"*"`), `repo` (mandatory string or `"*"`)
- `pr` (optional; omit when unused): `read`, `create`, `update`, `approve`, `merge`
- `issue` (optional; omit when unused): `read`, `create`, `update`
- `branch` (mandatory for `git.*`, omit for `gh.*`): `read` (**always** `"branch": "*"`), `create`, `update`, `delete`

On command denial:
1. Build the **smallest** valid `<permission-string>` (omit empty/unused keys).
2. Call `ask_permission` with `Action="custom"` and `Target=<permission-string>` (never set `BypassSandbox`).
3. Re-run the exact denied command and verify exit code `0`.

### Step 3: Pre-Mutation Blast-Radius Check
Before any `gh.merge`, `gh.approve`, `git.update` (existing branch), or `git.delete`:
```powershell
git status --short --branch
git diff --stat origin/main..HEAD
gh pr view 123 -R ORG/REPO --json state,mergeable,reviewDecision,statusCheckRollup
```
Verify branch protection status, CI check status, and exact target branch before mutating remote state.

---

## 4. Verification Gates

- **Just-In-Time Gate**: Zero `ask_permission` calls issued before a command actually returns a sandbox/permission denial.
- **Minimal-Tuple Gate**: Every permission string omits unused `pr`/`issue` keys and specifies concrete `org`/`repo`/`branch` values wherever known.
- **Clean Exit Gate**: Re-executed `gh` or `git` command exits `0` with no leaked PAT strings in stdout/stderr or `.git/config`.

---

## 5. Interactive Workflow Integration

- **`/grill-me` (Pre-Mutation Interrogation)**: Before requesting write escalation (`gh.merge`, `git.update` with force-push, `git.delete`), ask one question at a time with defaults: *"Should PR #123 be squash-merged, rebased, or left as a merge commit after checks pass (default: squash-merge only if CI is green and branch protection allows)?"*, *"Is force-pushing (`--force-with-lease`) to feature branch `X` authorized over teammate commits, or should we append a fixup commit?"*, and *"Do you want the remote feature branch deleted after merge?"*
- **`/boost` (Deep Diagnostic Escalation)**: Escalate to `/boost` when untangling complex GitHub Ruleset vs. legacy Branch Protection conflicts, resolving divergent multi-remote refspecs, or auditing cross-org fine-grained PAT / GitHub App OIDC permission boundaries.
- **`/learn` (Incident-to-Rule Capture)**: Whenever a `gh` pipeline fails in the sandbox (e.g., piping to `grep` or requesting `gh.read` instead of `git.read` for commit history), capture the exact working pipe-free command pattern via `/learn` so future sessions hit zero unnecessary denials.
- **`/automatic-choose-skills` (Cross-Domain Handoffs)**: Route SemVer tagging, Changesets, and release drafting to `git-release-prep`, CI/CD GitHub Actions workflow editing to `devops-ci-cd-github`, and multi-service OAuth/MCP credential audits to `tool-integration-intelligence`.
