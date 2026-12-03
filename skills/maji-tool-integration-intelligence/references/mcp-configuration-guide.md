# Antigravity MCP Configuration Guide

## 1. Configuration Locations
- **Global**: `~/.gemini/config/mcp_config.json` (available across all workspaces).
- **Workspace**: `.agents/mcp_config.json` (scoped to the active project).

## 2. Configuration Rules
1. **Inspect First**: Always read existing `mcp_config.json` before modifying.
2. **No Overwrites / Duplicates**: Never overwrite existing server definitions or register duplicate server names.
3. **Prefer Built-in Store**: Use the Antigravity Marketplace / built-in MCP Store when an official integration exists; use custom MCP config only when justified.
4. **Verify Schema**: Do not invent transport options or unsupported fields; verify against current Antigravity MCP docs via `search_web`.

## 3. Transport & Lifecycle Checklist
- **stdio**: Local process; verify executable exists on `PATH`, check stderr logs on startup failure.
- **Streamable HTTP**: Remote server; verify endpoint URL, TLS, custom headers, timeouts, and OAuth/bearer auth.
- **Capability Discovery**: Inspect actual exposed `tools`, `resources`, and `prompts` after connection—never assume from server name.
