---
name: agy-customizations
description: >-
  Comprehensive guide and reference for the Antigravity Customization System.
  Use to explain how customizations work, their loading priority, discovery mechanisms,
  and to guide the creation of skills, rules, plugins, hooks, and MCP servers.
---

# Antigravity Customization Compiler & Extension Architecture

## 1. Mental Model: The Five-Layer Customization Stack
Antigravity customizations behave like a **layered configuration compiler**: higher-precedence workspace definitions shadow global defaults, while progressive disclosure keeps cold-start context lean. Every customization primitive trades off **token cost**, **determinism**, and **trigger latency**:

| Primitive | Discovery Root | Context Cost | Determinism | Guide |
| :--- | :--- | :--- | :--- | :--- |
| **Rules** | `GEMINI.md`, `AGENTS.md`, `.agents/rules/*.md` | Always injected (for directory-scoped) or on-demand (`model_decision`) | High (prose constraint) | [docs/rules.md](./docs/rules.md) |
| **Skills** | `skills/<name>/SKILL.md` | `name` + `description` always loaded; body loaded on trigger | Medium–High (procedural runbook) | [docs/skills.md](./docs/skills.md) |
| **Plugins** | `plugins/<name>/plugin.json` | Aggregates skills, rules, hooks, and MCP servers | High (namespaced bundle) | [docs/plugins.md](./docs/plugins.md) |
| **Hooks** | `hooks.json` | Zero prompt tokens until `injectSteps` fires | **Absolute** (shell/process gate) | [docs/hooks.md](./docs/hooks.md) |
| **MCP Servers** | `mcp_config.json` | Tool schemas injected on server connect | **Absolute** (typed tool RPC) | [docs/mcp_servers.md](./docs/mcp_servers.md) |
| **JSON Registries** | `skills.json`, `plugins.json` | Filters external paths via `include_only` / `exclude` regexes | High (explicit manifest) | [docs/json_configs.md](./docs/json_configs.md) |

## 2. Activation Scope & Exclusions
- **Activate when**: Authoring, debugging, refactoring, or auditing `SKILL.md`, `GEMINI.md`/`AGENTS.md`, `.agents/rules/*.md`, `hooks.json`, `mcp_config.json`, `plugin.json`, `skills.json`, `plugins.json`, or diagnosing shadowing/token-budget issues.
- **Exclude**: General application code outside Antigravity configuration, or inventing undocumented schema fields not grounded in `./docs/`. Surface-level `agy` CLI flags or IDE shortcuts belong in `antigravity_guide`.

## 3. Precedence & Discovery Audit Procedure
Before writing a new customization, inspect the active resolution chain (workspace `.agents/` -> declared `skills.json`/`plugins.json` -> global `~/.gemini/config/` -> built-ins):

```powershell
# 1. Inspect global skills, plugins, hooks, and MCP config
Get-ChildItem "$env:USERPROFILE\.gemini\config\skills" -Directory -ErrorAction SilentlyContinue | Select-Object Name
Get-Content "$env:USERPROFILE\.gemini\config\mcp_config.json" -ErrorAction SilentlyContinue

# 2. Inspect workspace overrides walking up to repo root
Get-ChildItem ".agents" -Recurse -ErrorAction SilentlyContinue | Select-Object FullName

# 3. Validate JSON configs (hooks.json, mcp_config.json, skills.json) syntax cleanly
Get-ChildItem ".agents","$env:USERPROFILE\.gemini\config" -Include "hooks.json","mcp_config.json","skills.json","plugins.json" -Recurse -ErrorAction SilentlyContinue |
  ForEach-Object { try { $_ | Get-Content -Raw | ConvertFrom-Json | Out-Null; "$($_.FullName): VALID" } catch { "$($_.FullName): INVALID - $_" } }
```

## 4. Production Failure Modes & Veteran Guardrails
1. **Hook Infinite Loop (`Stop` / `PostInvocation`)**: Returning `{"decision": "continue"}` in a `Stop` hook or `{"terminationBehavior": "force_continue"}` in `PostInvocation` without reading `executionNum` / `invocationNum` or checking a bounded retry counter traps the agent loop until `max_steps_exceeded`. **Invariant**: Always cap hook-forced retries (`executionNum <= 3`) and emit a concrete diagnostic reason.
2. **Grouped vs. Flat Hook Schema Mismatch**: `PreToolUse` and `PostToolUse` require `[{"matcher": "...", "hooks": [...]}]` wrappers, whereas `PreInvocation`, `PostInvocation`, and `Stop` expect a **flat array** of handler objects directly. Nesting `"hooks": [...]` inside `Stop` triggers silent or language-server parse failures.
3. **Shallow `PreToolUse` `overwrite` Clobbering**: The `overwrite` object in `PreToolUse` performs a **top-level shallow merge** into `toolCall.args`. Overwriting a nested dictionary replaces the entire nested object wholesale—read the incoming `toolCall.args` from `stdin` and merge sub-keys in your hook script before returning `overwrite`.
4. **Windows `cmd /c` vs. Unix `sh -c` Hook Traps**: Hook commands run via `cmd /c` on Windows and `sh -c` on Unix with CWD set to the directory containing `hooks.json`. Bash-isms (`./script.sh`, `&&`, single-quoted JSON) fail on Windows; invoke `python scripts/check.py` or `node scripts/check.mjs` for portable execution.
5. **Skill Name-vs-Directory Shadowing**: When `SKILL.md` frontmatter `name:` differs from its parent folder name, discovery, `include_only`/`exclude` regex filtering in `skills.json`, and workspace overrides diverge unpredictably. Enforce `name == directory_name` via CI validation.
6. **Global `always_on` & Description Budget Creep**: Marking domain-specific rules `always_on` or writing 300-word `SKILL.md` `description:` blocks taxes every single turn across every repo. Keep universal invariants tiny, scope domain rules to subdirectories or `model_decision`, and keep `SKILL.md` descriptions crisp (<80 words) while moving bulk tables into `references/` or `docs/`.
7. **Deprecated Dual-Endpoint MCP `/sse` Configs**: New remote MCP servers follow the 2025/2026 **Streamable HTTP** single-endpoint spec (`/mcp`) rather than legacy stateful `/sse` + `/messages`; verify whether a remote server requires `serverUrl` or Streamable HTTP headers before deploying behind serverless gateways.

## 5. `/grill-me`, `/learn`, `/boost` & Skill Persistence Workflows
- **`/grill-me` Before Scaffolding**: Ask one constraint question at a time before generating customizations: (1) *Scope*: project `.agents/` (committed for team) vs global `~/.gemini/config/`? (2) *Enforcement*: advisory (`AGENTS.md` rule), procedural (`SKILL.md`), or deterministic (`PreToolUse`/`Stop` hook)? (3) *Failure impact*: what happens if the hook times out (default 30s) or blocks a valid command?
- **`/learn` Persistence Architecture**: When `/learn` captures a new project convention or debugging lesson, route it intentionally:
  - One-paragraph directory invariant (e.g., *"Never use `&&` in Windows PowerShell scripts"*) -> append to `<subdir>/AGENTS.md` or `.agents/rules/`.
  - Multi-step workflow with scripts/checks -> author or update a skill under `.agents/skills/<name>/SKILL.md` (with `references/` for bulky catalogs).
  - Hard security/lint gate -> implement a `hooks.json` script with bounded retry checks.
- **`/boost` Escalation**: Use `/boost` when debugging cross-plugin hook ordering conflicts, `stdio` MCP JSON-RPC framing crashes (`stdout` pollution by debug `print()`), or `skills.json` `inherits` regex collisions.
- **`/automatic-choose-skills` Hand-Offs**: Route custom MCP server coding to `mcp-server-developer`, external API/MCP connection testing to `tool-integration-intelligence`, and surface-specific `agy` CLI/IDE questions to `antigravity_guide`.

## 6. 2026–2040 Verification Checklist
- [ ] `SKILL.md` YAML frontmatter parses cleanly and `name` matches the directory name verbatim.
- [ ] All relative links to `./docs/`, `./references/`, and `./scripts/` resolve to existing files.
- [ ] `hooks.json` separates grouped (`PreToolUse`/`PostToolUse`) from flat (`PreInvocation`/`PostInvocation`/`Stop`) schemas, uses camelCase stdin fields (`conversationId`, `stepIdx`, `executionNum`), and bounds loop continuations.
- [ ] Zero secrets or raw tokens committed inside `mcp_config.json`—reference environment variables instead.
