---
name: migrate-workflows
description: >-
  Automatically migrate legacy Antigravity workflows (.agents/workflows/*.md,
  global_workflows/*.md, workflows.json) to modern Agent Skills (skills/<name>/SKILL.md)
  across global and workspace scopes. Performs lossless conversion, YAML frontmatter
  sanitization, trigger deduplication, and reversible .bak archiving. Do not use to author
  greenfield skills without legacy workflow sources (use agy-customizations instead).
---

# Legacy Workflow-to-Skill Migration

## 1. Mental Model: Strangler-Fig Lossless Cutover

Migrating legacy `.md` workflows into structured Agent Skills is a **reversible state transition**, never a destructive cleanup:

$$\text{Discover All Scopes} \longrightarrow \text{Shadow-Generate SKILL.md} \longrightarrow \text{Validate YAML \& Links} \longrightarrow \text{Archive .md.bak + Prune workflows.json}$$

Legacy workflows must remain untouched until the target `SKILL.md` passes frontmatter, path-normalization, and trigger-collision validation. Only then are old workflow files moved to `.md.bak`—never permanently deleted (`rm` / `Remove-Item`).

See [Workflow-to-Skill Mapping & YAML Sanitization Patterns](references/workflow-to-skill-mapping-patterns.md) for frontmatter quoting rules, `$ARGUMENTS` conversion, `workflows.json` cleanup, and instant rollback steps.

---

## 2. Production Failure Modes (Antigravity Migration Traps)

1. **Silent Trigger-Collision Shadowing**: Leaving `deploy.md` active inside `.agents/workflows/` after creating `skills/deploy/SKILL.md` causes Antigravity's slash-command/router resolver to load duplicate or stale instructions. Always atomically pair `SKILL.md` creation with `.md -> .md.bak` archiving and `workflows.json` pruning.
2. **Unquoted YAML Colon Parse Failure**: Legacy workflow headers like `# Deploy: Staging -> Prod` copied verbatim into `description: Deploy: Staging -> Prod` without YAML block scalars (`>-`) or quotes fail strict YAML frontmatter parsers silently, causing the skill to vanish from discovery.
3. **Symlink & Windows Junction Double-Discovery**: Global `~/.gemini/config/skills` is often a Windows Directory Junction (`mklink /J`) pointing into a git repository's `skills/` tree. Scanning both global and workspace paths blindly without resolving canonical `realpath` causes duplicate migration plans or accidental overwriting of tracked repo skills.
4. **CWD-Relative Reference Drift**: Legacy single-file workflows often reference `./scripts/check.ps1` assuming workspace-root execution. Inside a modular skill (`skills/<name>/SKILL.md`), helper docs and scripts live inside the skill directory (`references/`, `scripts/`) while project files live in workspace root—explicitly disambiguate skill-relative vs. workspace-relative paths during conversion.
5. **Clobbering Upgraded Skills**: Blindly converting an older `foo.md` workflow when `skills/foo/SKILL.md` already exists overwrites months of refined skill engineering. Enforce **strict skip-on-exists**: mark existing targets as `Already Migrated` and only archive the stale legacy `.md`.

---

## 3. Migration Execution Workflow

### Step 1: Cross-OS Discovery Scan (Read-Only)
Adapt paths to host OS (`%USERPROFILE%` on Windows, `$HOME` on macOS/Linux) and check both legacy directories and `workflows.json` manifests:
```powershell
$globalRoots = @("$env:USERPROFILE\.gemini\config\global_workflows", "$env:USERPROFILE\.gemini\config\workflows")
$wsRoots = @(".agents\workflows", "_agents\workflows", ".agent\workflows", "_agent\workflows")
($globalRoots + $wsRoots) | Where-Object { Test-Path $_ } | ForEach-Object {
    Get-ChildItem -Path $_ -Filter *.md -File | Select-Object FullName, Length, LastWriteTime
}
```
Resolve the canonical skills destination via `Resolve-Path` (detecting whether `~/.gemini/config/skills` is a junction to a git repo).

### Step 2: Dry-Run Migration Plan & Collision Audit
Before writing a single file, present a unified status table to the user:
- **`Pending`**: Legacy `<name>.md` has no matching `<skills_dir>/<name>/SKILL.md`.
- **`Already Migrated (Archive Only)`**: Target `SKILL.md` already exists; preserve target untouched and only archive `<name>.md` -> `<name>.md.bak`.
- **`Merge Candidate`**: Legacy workflow overlaps semantically with an existing skill (flag for consolidation rather than creating noisy duplicates).

### Step 3: Convert, Sanitize & Validate
For each `Pending` workflow:
1. Normalize folder slug (`lowercase-kebab-case`) and set YAML `name: <slug>` matching the directory name exactly.
2. Wrap `description:` in `>-` folded scalar (avoiding colon/quote breakage) summarizing *when to trigger* and *when not to trigger*.
3. Convert legacy `$ARGUMENTS` / placeholder prompts into explicit structured parameters or interactive `/grill-me` questions.
4. Write `<skills_dir>/<slug>/SKILL.md` (and extract long checklists into `references/` if `>150` lines).

### Step 4: Verify Before Archiving & Git Hygiene
Run frontmatter + discovery verification on every generated `SKILL.md`, **then** rename legacy `<name>.md` to `<name>.md.bak` (via `git mv` if tracked inside git) and prune migrated keys from `workflows.json` (validating valid JSON afterward).

---

## 4. Verification Gates

- **Zero-Loss Archive Gate**: Every migrated `.md` exists as `.md.bak`; zero files deleted permanently.
- **Frontmatter & Discovery Gate**: Python/YAML check confirms every new `SKILL.md` starts with `---`, `name == dir_name`, non-empty `description`, and zero broken relative Markdown links.
- **JSON Integrity Gate**: Any modified `workflows.json` parses cleanly (`python -m json.tool workflows.json`) with no trailing commas.
- **Clean State Exit**: If zero legacy `.md` or `workflows.json` entries exist, report `Already Clean` and exit without touching files.

---

## 5. Interactive Workflow Integration

- **`/grill-me` (Pre-Migration Interrogation)**: When legacy workflows overlap with existing skills or target both global and workspace scopes, ask one question at a time with defaults: *"Legacy workflow `release.md` overlaps with `git-release-prep`—archive it as a duplicate or merge its custom checklist into a local project reference (default: merge custom steps, then archive `.md.bak`)?"*, *"Should global workflows migrate into `~/.gemini/config/skills/` or into your active workspace's `.agents/skills/`?"*
- **`/boost` (Deep Migration Escalation)**: Escalate to `/boost` when migrating 20+ intertwined workspace workflows containing cross-workflow calls, custom MCP tool dependencies, or broken relative scripts that require refactoring into a cohesive multi-skill architecture.
- **`/learn` (Pattern-to-Rule Capture)**: Whenever a legacy workflow encodes hard-won team guardrails (e.g., forbidden deploy branches or mandatory test flags), decide via `/learn` whether those belong in an always-on workspace rule (`AGENTS.md` / `.gemini/rules/`) vs. an on-demand skill.
- **`/automatic-choose-skills` (Cross-Domain Handoffs)**: Delegate fresh skill authoring, plugin packaging, and discovery priority questions to `agy-customizations`, Antigravity IDE/CLI directory layout checks to `antigravity_guide`, and git commit hygiene during workspace migrations to `git-release-prep`.
