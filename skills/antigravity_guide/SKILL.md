---
name: antigravity_guide
description: Provides a comprehensive guide, quick reference, and sitemap for Google Antigravity (AGY), including the Antigravity CLI (agy), Antigravity 2.0, Antigravity IDE, Python SDK, slash commands, keybindings, and customizations (skills, rules, MCP, sidecars). Activate this skill when the user asks questions about how to use, configure, or customize Antigravity, AGY, the agy CLI, the Antigravity IDE, or Antigravity 2.0.
---

# Master Google Antigravity (AGY) Guide & Sitemap

## 1. Intended Role & Domain
- **Primary Domain**: Google Antigravity (AGY) Platform Reference & Configuration
- **Target Roles**: Antigravity Users, Plugin/Skill Authors, Platform Administrators
- **Architectural Layer**: AGY CLI, IDE, Antigravity 2.0 App, Python SDK & Customizations

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Questions about `agy` CLI, Antigravity IDE, Antigravity 2.0, Python SDK, slash commands, keybindings, skills, rules, hooks, plugins, MCP, or sidecars.
- **Explicit Exclusions**:
  - Creating/editing a specific customization file in depth -> also consult `/agy-customizations`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Read Offline Surface Subdocs First
Depending on which surface the user is asking about, read the corresponding file in `references/`:
- **Antigravity CLI (`agy`)**: [references/cli.md](references/cli.md) — slash commands, features, settings, best practices.
- **Antigravity IDE**: [references/ide.md](references/ide.md) — standalone AI-first IDE, sidebar chat panels, inline code lenses.
- **Antigravity 2.0**: [references/app.md](references/app.md) — parallel desktop app, left-hand sidebar, chat canvas, HTML Auxiliary Pane (Subagents, Background Tasks, Artifacts, Files Changed, Terminals).
- **Antigravity SDK**: [references/sdk.md](references/sdk.md) — Python SDK (`https://github.com/google-antigravity/antigravity-sdk-python`) for programmatic agent leasing, orchestration APIs, and custom tools.

### Step 2 - Smart Hybrid Retrieval (Live Docs & CLI Probe)
Probe the local `agy` installation when troubleshooting, and use `search_web` for latest updates, Vertex AI integrations, or details not in `references/` from the official sitemap:
```bash
agy --version 2>$null
```
<!-- LINT.IfChange(sitemap) -->
- **Main Documentation Home**: `https://antigravity.google/docs`
- **Skills**: `https://antigravity.google/docs/skills`
- **Rules**: `https://antigravity.google/docs/rules-workflows`
- **Hooks**: `https://antigravity.google/docs/hooks`
- **Plugins**: `https://antigravity.google/docs/plugins`
- **Sidecars**: `https://antigravity.google/docs/sidecars`
- **Model Context Protocol (MCP)**: `https://antigravity.google/docs/mcp`
- **Browser Automation & Testing**: `https://antigravity.google/docs/ide/browser`
- **Agent Permissions & Security**: `https://antigravity.google/docs/permissions`
- **Changelog & Release Notes**: `https://antigravity.google/changelog`
- **Troubleshooting & Support**: `https://antigravity.google/support`
<!-- LINT.ThenChange(//depot/google3/third_party/gemini_coder/agent_ui_toolkit/dev/appVariant/externalAppVariant.ts:custom_links) -->

## 4. Efficiency, Effectiveness & Creativity
- **Offline-First Lookup**: Reading `references/*.md` is instant and avoids network latency; only hit live URLs for release-specific or undocumented edge cases.
- **Exact Flag/Command Citation**: Always provide copy-pasteable `agy` CLI commands or JSON/YAML config snippets.

## 5. Verification Gates & Quality Standards
- **Accurate Attribution**: Only cite commands, keybindings, and config keys observed in `references/*.md` or fetched live docs.
- **Surface Clarity**: Clearly distinguish between `agy` CLI, Antigravity IDE, and Antigravity 2.0 Desktop behaviors.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Guessing Undocumented Flags**: Never invent `agy` CLI flags from memory; verify in `references/cli.md` or live docs.
- **Edge Case — Version Drift**: If a feature was recently released, check `https://antigravity.google/changelog` before assuming it doesn't exist.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Verify Live Behavior**: Check current local configuration, installed plugin state, and official docs before giving flag/path advice—never invent undocumented config keys.
- **Least-Friction Solutions**: Point users to the exact command, file path, or slash command (`/plan`, `/goal`, `/grill-me`, `/learn`, `/compact`) that solves their bottleneck fastest.
- **Clear Boundaries**: Separate workspace project overrides from global machine settings cleanly.
