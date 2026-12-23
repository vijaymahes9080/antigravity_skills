# Antigravity MCP Configuration Guide

## 1. Configuration Locations & Precedence
- **Global**: `~/.gemini/config/mcp_config.json` (available across all workspaces).
- **Workspace**: `.agents/mcp_config.json` (scoped to the active project; preferred for repo-specific DBs or APIs).

## 2. Configuration Rules
1. **Inspect First**: Always read existing `mcp_config.json` before modifying; check for duplicate server keys across global and workspace scopes.
2. **No Blind Overwrites**: Preserve sibling server entries and existing env mappings.
3. **Prefer Built-in Store / Lean CLIs**: Use official Marketplace connectors or lean CLIs (`gh`, `@playwright/cli`) before adding custom high-overhead MCP servers.
4. **Windows `stdio` Trap**: On Windows, `npx` / `uvx` wrappers in `mcp_config.json` may fail spawn resolution without `.cmd` or `cmd /c` depending on the host launcher—probe the exact binary path (`Get-Command npx.cmd`) first.
5. **Verify Schema**: Do not invent transport fields; confirm current Antigravity/MCP docs via `search_web`.

## 3. Transport & Lifecycle Checklist
- **Local (`stdio`)**: Confirm executable on `PATH`, ensure all server diagnostics go to `stderr` (never `stdout`), and inject secrets via `env` references rather than CLI args.
- **Remote (`Streamable HTTP`)**: Verify `POST /mcp` endpoint URL, TLS chain, `Origin` validation, `MCP-Protocol-Version` headers, and OAuth 2.1 bearer auth.
- **Capability Discovery**: Inspect live `tools/list`, `resources/list`, and `prompts/list` schemas after connecting—never infer parameter names from server branding.
