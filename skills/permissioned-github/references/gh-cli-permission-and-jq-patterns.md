# Permission Tuple Catalog & Pipe-Free `gh` Recipes

## 1. Exact `ask_permission` Reference Table

| Operation | Exact `<permission-string>` | Notes |
| :--- | :--- | :--- |
| Fetch / clone / inspect remote commits | `git.read({"org": "myorg", "repo": "myrepo", "branch": "*"})` | `git.read` always requires `"branch": "*"` |
| Push brand-new branch | `git.create({"org": "myorg", "repo": "myrepo", "branch": "feat/auth"})` | Never request `"*"` when branch name is known |
| Push commits to existing branch | `git.update({"org": "myorg", "repo": "myrepo", "branch": "feat/auth"})` | Required for force-push too (`--force-with-lease` only) |
| Delete remote branch | `git.delete({"org": "myorg", "repo": "myrepo", "branch": "feat/old"})` | Confirm branch merged before deleting |
| Read / search PRs | `gh.read({"org": "myorg", "repo": "myrepo", "pr": "*"})` | Omit `issue` and `branch` |
| Create PR | `gh.create({"org": "myorg", "repo": "myrepo", "pr": "*"})` | — |
| Comment / edit PR #123 | `gh.update({"org": "myorg", "repo": "myrepo", "pr": "123"})` | Pin exact PR number when known |
| Approve / merge PR #123 | `gh.approve({"org": "myorg", "repo": "myrepo", "pr": "123"})` / `gh.merge(...)` | Verify status checks first |
| Read / create / update Issue #42 | `gh.read/create/update({"org": "myorg", "repo": "myrepo", "issue": "42"})` | Omit `pr` |

## 2. Pipe-Free `gh` Filtering (`--json` + `--jq`)

Because shell pipes (`|`) are blocked in restricted `gh` runners, push filtering directly into `gh`:

```powershell
# List open PRs targeting main with author and mergeable state (no pipe!)
gh pr list -R myorg/myrepo --base main --state open --json number,title,author,mergeStateStatus --jq '.[] | "\(.number)\t\(.author.login)\t\(.mergeStateStatus)\t\(.title)"'

# Inspect failed CI check runs on PR #123
gh pr checks 123 -R myorg/myrepo --json name,state,bucket --jq '.[] | select(.bucket == "fail")'

# Search issues by label and sort newest first
gh issue list -R myorg/myrepo --label bug --limit 20 --json number,title,updatedAt --jq 'sort_by(.updatedAt) | reverse | .[] | "#\(.number): \(.title)"'
```

## 3. 2026+ Token & Branch Governance Invariants

- **Fine-Grained PATs & GitHub Apps**: Prefer short-lived GitHub App installation tokens or fine-grained PATs scoped to a **single repository** (`Contents: Read & Write`, `Pull requests: Read & Write`) over classic repo-wide `repo` PATs.
- **Rulesets Over Legacy Branch Protection**: Check `gh api repos/ORG/REPO/rulesets` (via `gh.read`) when pushes fail unexpectedly—repository rulesets can enforce signed commits, linear history, and merge queues even when legacy branch protection appears empty.
