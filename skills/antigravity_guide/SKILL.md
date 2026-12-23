---
name: antigravity_guide
description: Provides a comprehensive guide, quick reference, and sitemap for Google Antigravity (AGY), including the Antigravity CLI (agy), Antigravity 2.0, Antigravity IDE, Python SDK, slash commands, keybindings, and customizations (skills, rules, MCP, sidecars). Activate this skill when the user asks questions about how to use, configure, or customize Antigravity, AGY, the agy CLI, the Antigravity IDE, or Antigravity 2.0.
---

# Google Antigravity (AGY) Platform Architecture & Field Guide

## 1. Surface Topology & Mental Model
Think of Google Antigravity not as four unrelated apps, but as **one Cortex/agent runtime exposed through four distinct UI surfaces** sharing a common customization loader:

| Surface | Runtime Shape | Primary Control Surface | Key Distinction | Reference |
| :--- | :--- | :--- | :--- | :--- |
| **Antigravity CLI (`agy`)** | Go-powered terminal binary | TUI slash commands, `~/.gemini/antigravity-cli/settings.json` | Plain-text tool output; ideal for headless automation & SSH | [references/cli.md](references/cli.md) |
| **Antigravity 2.0 App** | Electron desktop orchestrator | Projects sidebar, `@` mentions, HTML Auxiliary Pane, cron tasks | Renders rich **MCP Apps** (inline/aux HTML); multi-conversation | [references/app.md](references/app.md) |
| **Antigravity IDE** | AI-first VS Code fork | Tab/Supercomplete, `Cmd/Ctrl+I` inline, Code Lenses, Sidebar Agent | Visual diff overlays & diagnostic auto-fix inside editor | [references/ide.md](references/ide.md) |
| **Antigravity Python SDK** | `google-antigravity` PyPI wheel | `Agent(LocalAgentConfig(...))` async context manager | Bundles compiled runtime binary; **defaults to read-only** | [references/sdk.md](references/sdk.md) |

## 2. Activation Boundaries
- **Trigger on**: `agy` CLI flags/config, Antigravity 2.0 permissions/aux pane/cron, IDE keybindings/modalities, Python SDK (`CapabilitiesConfig`, streaming `thoughts`/`tool_calls`), slash commands (`/plan`, `/goal`, `/grill-me`, `/learn`, `/boost`, `/compact`), or official documentation URLs.
- **Hand off**: Deep authoring of `hooks.json`, `mcp_config.json`, `skills.json`, `plugins.json`, or `SKILL.md` internals routes to `/agy-customizations`.

## 3. Diagnostic Probes & Offline-First Lookup
Always read the surface file in `references/` first, then probe the live local runtime before quoting paths or flags:

```powershell
# Verify CLI binary and active version
agy --version 2>$null

# Inspect global vs project customization roots and CLI config
Get-Item "$env:USERPROFILE\.gemini\antigravity-cli\settings.json" -ErrorAction SilentlyContinue
Get-ChildItem "$env:USERPROFILE\.gemini\config" -ErrorAction SilentlyContinue | Select-Object Name
Get-ChildItem ".agents" -Recurse -Depth 2 -ErrorAction SilentlyContinue | Select-Object FullName
```

When live changelog or Vertex/enterprise updates are needed beyond `references/`, use `search_web` against the official sitemap:
<!-- LINT.IfChange(sitemap) -->
- **Main Docs**: `https://antigravity.google/docs` | **Changelog**: `https://antigravity.google/changelog` | **Support**: `https://antigravity.google/support`
- **Customization Docs**: `https://antigravity.google/docs/skills` · `/rules-workflows` · `/hooks` · `/plugins` · `/sidecars` · `/mcp`
- **IDE & Security**: `https://antigravity.google/docs/ide/browser` · `https://antigravity.google/docs/permissions`
<!-- LINT.ThenChange(//depot/google3/third_party/gemini_coder/agent_ui_toolkit/dev/appVariant/externalAppVariant.ts:custom_links) -->

## 4. Production Failure Modes (Veteran Field Notes)
1. **SDK Silent Read-Only Trap**: Instantiating `LocalAgentConfig(...)` without `capabilities=CapabilitiesConfig()` silently restricts the agent to read-only exploration—file edits and shell tools never register.
2. **Surface Directory Drift**: Hook `transcriptPath` and `artifactDirectoryPath` resolve to different root folders per surface (`antigravity-cli/`, `antigravity/`, `antigravity-ide/`). Scripts assuming `~/.gemini/antigravity/` break when invoked from `agy` CLI.
3. **MCP Apps vs. CLI Parity Mismatch**: Interactive HTML views rendered by MCP Apps work in Antigravity 2.0 App and IDE, whereas `agy` CLI falls back to plain-text tool output. Always verify tool schemas return clean textual summaries alongside UI payloads.
4. **Global vs. Project Policy Precedence Confusion**: Project-level settings in Antigravity 2.0 override global `Tool Execution Policy`, `Sandbox Mode`, and `Permission Grants`. Users debugging "ignored global allowlists" almost always have a stricter per-project override active.
5. **Skill Description Token-Budget Exhaustion**: Every installed skill injects `name` and `description` into the base prompt on every turn. Dumping dozens of unpruned plugin bundles degrades instruction following across all surfaces.
6. **Legacy MCP `/sse` Connection Drops**: Remote MCP endpoints built on dual-route HTTP+SSE (`/sse` + `/messages`) suffer sticky-session failures behind load balancers; migrate remote endpoints to the 2025/2026 **Streamable HTTP** single-endpoint (`/mcp`) transport (`agy mcp add`).

## 5. Built-In Slash Workflow Integration
Antigravity surfaces expose four compounding meta-workflows that prevent wasted tokens and silent drift:
- **`/grill-me` (Pre-Flight Specification Lock)**: Run before risky multi-file or permissions changes in App/CLI/IDE. The agent asks one targeted constraint question at a time (surface target, sandbox policy, workspace vs global scope) with a recommended default until ambiguities close.
- **`/learn` (Cross-Session Rule & Skill Capture)**: After solving a gnarly `agy` PATH issue, hook syntax error, or project-specific MCP quirk, invoke `/learn` to extract the invariant into `.agents/rules/` (directory-scoped) or a `SKILL.md` procedure—rather than repeating the fix in future sessions.
- **`/boost` (Deep Reasoning Escalation)**: Escalate to `/boost` when diagnosing multi-surface regressions (e.g., an MCP server failing only inside `proceed-in-sandbox` mode, or SDK subagent deadlocks across worktrees).
- **`/automatic-choose-skills` (Cross-Domain Routing)**: Delegate complex platform tasks cleanly: customization schemas -> `agy-customizations`, MCP server implementation -> `mcp-server-developer`, headless browser debugging -> `playwright-cli`.

## 6. 2026–2040 Forward-Looking Invariants
- **Treat Workspace `.agents/` as Versioned Infrastructure**: Commit project rules, `skills.json`, and `plugins.json` in Git so `agy` CLI, IDE, and Antigravity 2.0 App stay deterministic across machines and teammates.
- **Zero-Guess Flag Verification**: Never extrapolate CLI flags or JSON keys from memory; verify against `agy --help`, `/help` inside the TUI, `references/*.md`, or `https://antigravity.google/docs/cli/reference`.
- **Sandboxed-First Execution**: Prefer `proceed-in-sandbox` plus narrow `Command Allowlist` entries over `always-proceed` when running untrusted repositories or third-party MCP servers.
