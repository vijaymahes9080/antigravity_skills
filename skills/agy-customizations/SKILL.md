---
name: agy-customizations
description: >-
  Comprehensive guide and reference for the Antigravity Customization System.
  Use to explain how customizations work, their loading priority, discovery mechanisms,
  and to guide the creation of skills, rules, plugins, hooks, and MCP servers.
---

# Master Antigravity Customization System Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Agentic Platform Architecture & Developer Tooling (Antigravity / AGY)
- **Target Roles**: Platform Engineer, AI Tooling Architect, Developer Experience (DevEx) Engineer
- **Architectural Layer**: Layer 1 (Core Platform Configuration & Extensibility)
- **Supported Invocations**: `/agy-customizations`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "antigravity customization", "create agy skill", "agy rules", "hooks.json", "mcp_config.json", "skills.json", "plugins.json", "progressive disclosure".
- **Contextual Inferences**: User asks how Antigravity discovers, prioritizes, or loads skills, rules, plugins, hooks, or MCP servers; user wants to author or debug a custom `SKILL.md` or `.agents/rules/*.md`.
- **Explicit Exclusions**:
  - Do NOT use for general application code unrelated to Antigravity configuration.
  - Do NOT invent undocumented Antigravity config keys—verify against the local `./docs/` references.

## 3. Real-Time Execution & Research Workflow

### Step 1: Select the Right Customization Type
| Type | Config File / Folder | Scope | Best For | Reference |
| :--- | :--- | :--- | :--- | :--- |
| **Rules** | `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md` | Contextual / Hierarchical | Enforcing coding styles, API restrictions, local guidelines | [Rules Guide](./docs/rules.md) |
| **Skills** | `skills/<name>/SKILL.md` | On-Demand (Progressive) | Teaching multi-step procedures, runbooks, tool workflows | [Skills Guide](./docs/skills.md) |
| **Plugins** | `plugins/<name>/plugin.json` | Bundle | Packaging related skills, rules, and MCP configs | [Plugins Guide](./docs/plugins.md) |
| **Hooks** | `hooks.json` | Lifecycle Event | Running scripts at lifecycle points (e.g., pre-tool execution) | [Hooks Guide](./docs/hooks.md) |
| **MCP Servers** | `mcp_config.json` | Tool Integration | Connecting external services and custom tool providers | [MCP Guide](./docs/mcp_servers.md) |

### Step 2: Inspect Discovery & Loading Precedence
1. **Workspace Project** (highest priority): `.agents/` (or `.agent/`, `_agents/`, `_agent/`) walking up from CWD to repository root (`.git`).
2. **Declared Configurations**: Explicitly listed in `skills.json` or `plugins.json` in the workspace.
3. **Global Discovery**: `~/.gemini/config/` (machine-local, applies across all workspaces).
4. **Built-in Customizations**: Default skills bundled with Antigravity.
5. **Global Declared Configurations**: Explicitly listed in global JSON configs ([JSON Configs Guide](./docs/json_configs.md)).

### Step 3: Author or Audit Customizations
- **Skills**: Place `SKILL.md` in `.agents/skills/<name>/SKILL.md` (workspace) or `~/.gemini/config/skills/<name>/SKILL.md` (global) with valid YAML frontmatter (`name:` matching the directory name, and a clear `description:`).
- **Rules**: Use `always_on` only for universal invariants; use `trigger: model_decision` for contextual rules so they load via progressive disclosure.
- **Inspect existing configs** before creating duplicates:
  ```powershell
  Get-ChildItem -Path "$env:USERPROFILE\.gemini\config\skills" -Directory | Select-Object Name
  Get-ChildItem -Path ".agents" -Recurse -ErrorAction SilentlyContinue | Select-Object FullName
  ```
- **Live Schema & Spec Check**: When authoring `hooks.json`, `mcp_config.json`, or `plugin.json`, verify against the local `./docs/` references first, and use `search_web` if checking newly released MCP transport or Antigravity CLI flags.

## 4. Efficiency, Effectiveness & Creativity
- **Progressive Disclosure**: Skills inject only `name` and `description` at startup; keep `description` crisp and trigger-rich so the model activates it accurately without bloating the base context.
- **Deduplication Awareness**: Antigravity deduplicates rules by resolved file path—never worry about a rule loading twice if it matches multiple triggers.
- **Modularize Large Skills**: Keep `SKILL.md` focused (~120–200 lines) and offload deep reference tables or scripts into `./docs/`, `./references/`, or `./scripts/` alongside `SKILL.md`.

## 5. Verification Gates & Quality Standards
- **Frontmatter Gate**: Every `SKILL.md` starts with `---`, has `name:` matching its parent folder, and a non-empty `description:`.
- **Path Resolution Gate**: All relative links (`./docs/...`, `./scripts/...`) resolve to existing files.
- **Precedence Check**: Confirm no unintended shadowing between workspace `.agents/` and global `~/.gemini/config/`.

## 6. Anti-Patterns & Edge Cases
- **Context Bloat**: Marking every rule `always_on` instead of `model_decision`, exhausting the context window.
- **Name Mismatch**: Setting `name:` in `SKILL.md` frontmatter different from the directory name, causing discovery/override mismatches.
- **Stale References**: Linking to moved or deleted `./docs/*.md` files without verifying their existence.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Progressive Disclosure Discipline**: Keep `SKILL.md` concise (~120–200 lines) with trigger-rich `description:` frontmatter; push deep catalogs and scripts into `./references/` and `./scripts/`.
- **Minimal `always_on` Surface**: Reserve `always_on` rules strictly for universal invariants—scope domain rules with `model_decision` to protect the context window.
- **Zero Shadowing Bugs**: Audit workspace `.agents/` vs. global `~/.gemini/config/` precedence and verify `name:` matches the directory name exactly.
