---
name: migrate-workflows
description: Automatically migrate legacy workflows to modern skills across global and workspace configurations. Scans for existing workflows, creates target SKILL.md files, and safely archives old workflow files.
---

# Master Workflow-to-Skill Migration

## 1. Intended Role & Domain
- **Primary Domain**: Antigravity Configuration & Legacy Migration Automation
- **Target Roles**: Workspace Maintainer, Platform Engineer, Antigravity Power User
- **Architectural Layer**: Layer 1 (Core System & Configuration)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"migrate workflows"`, `"convert legacy workflows"`, `"upgrade .agents/workflows to skills"`.
- **Contextual Inferences**: Discovering deprecated `.agents/workflows/*.md`, `_agents/workflows/*.md`, or `workflows.json` manifests in global or workspace configs.
- **Explicit Exclusions**:
  - Creating brand-new skills from scratch without legacy workflow sources -> use `agy-customizations`.

## 3. Real-Time Execution & Research Workflow
1. **Discover Legacy Workflows** (adapt paths to host OS—`%USERPROFILE%` on Windows, `$HOME` on macOS/Linux):
   - Global: `~/.gemini/config/global_workflows/*.md`, `~/.gemini/config/workflows/*.md`, `~/.gemini/config/workflows.json`
   - Workspace: `<root>/{.agents,_agents,.agent,_agent}/workflows/*.md` and `workflows.json`
   ```powershell
   Get-ChildItem -Path "$env:USERPROFILE\.gemini\config\global_workflows", "$env:USERPROFILE\.gemini\config\workflows" -Filter *.md -ErrorAction SilentlyContinue
   ```
2. **Check Idempotency & Present Plan**:
   - For each `<name>.md`, check if `<target_skills_dir>/<name>/SKILL.md` already exists (`Pending` vs `Already Migrated`).
3. **Convert & Write `SKILL.md`** (only if target does NOT exist):
   - Extract title/purpose, wrap in standard YAML frontmatter (`name`, `description`), and preserve all original instructions.
   - Write to `<target_skills_dir>/<name>/SKILL.md`.
4. **Archive Legacy Files Safely**:
   - Rename `<name>.md` to `<name>.md.bak` (never permanently delete).
   - Remove migrated entries from `workflows.json` if present.

## 4. Efficiency, Effectiveness & Creativity
- **Overwrite Protection**: Never overwrite an existing `SKILL.md`—skip conversion and proceed directly to archiving the legacy `.md` as `.md.bak`.
- **Batch Processing**: Process all discovered workflows in a single pass and present a unified summary table.
- **Git-Safe Migration**: When migrating workspace workflows inside a git repo, run `git status -s` first and stage `.bak` renames + new `SKILL.md` files cleanly so history is preserved (`git mv` where appropriate).

## 5. Verification Gates & Quality Standards
- Confirm every `Pending` workflow now has a valid `<target_skills_dir>/<name>/SKILL.md` with YAML frontmatter.
- Confirm every legacy `.md` workflow file has been safely renamed to `.md.bak`.
- Verify no broken JSON in any updated `workflows.json`.

## 6. Anti-Patterns & Edge Cases
- **Destructive Deletion**: Never `rm` / `Remove-Item` legacy workflow files; always rename to `.md.bak`.
- **Path Separator Mismatch**: Always display Windows paths with `\` on Windows and `/` on POSIX.
- **Clean State**: If no legacy workflows exist, report that global and workspace configs are already clean and exit.

## Master-Level Verification Gates
- **Frontmatter & Trigger Gate**: Every migrated `SKILL.md` must have valid YAML frontmatter (`name:` matching its folder, concise `description:`).
- **Safe Archive Gate**: Legacy workflow files are archived rather than deleted until the migrated skill is verified.

## Anti-Patterns to Avoid
- **Duplicate Triggers**: Leaving both the legacy workflow and the new skill active with overlapping names or triggers.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Lossless, Reversible Migration**: Archive legacy workflow files safely *only* after verifying the new `SKILL.md` passes frontmatter, trigger, and relative-link validation.
- **Zero Duplicate Triggers**: Consolidate overlapping legacy workflows into a single crisp skill rather than creating noisy look-alikes.
- **Verify Discovery**: Confirm each migrated skill appears cleanly with accurate name and description.
