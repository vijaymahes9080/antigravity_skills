# Harness Engineering

A **harness** is the deterministic engineering infrastructure surrounding an AI model — turning capable but probabilistic reasoning into reliable, auditable execution.

## 1. Four Pillars of an Agent Harness

1. **Information**: Expose accurate workspace maps, rules (`AGENTS.md`), API schemas, and docs so the model does not guess.
2. **Constraints**: Enforce least-privilege tool access, path/workspace boundaries, typed input/output schemas, and blocked destructive actions.
3. **Verification**: Run deterministic linters, type checkers, unit/integration tests, and validators immediately after state changes.
4. **Correction**: Feed concise structured error signals back into a bounded loop with retry/fallback caps and clean rollback.

## 2. Harness Responsibilities

| Responsibility | Design Requirement |
| :--- | :--- |
| **Capability Discovery** | Probe actual available tools, MCP servers, local/cloud models, and permissions before planning |
| **Model Selection & Routing** | Use lightest sufficient model for `FAST`/`STANDARD`; reserve reasoning/pro models for `DEEP`/`VERIFIED` |
| **Tool Discovery & Selection** | Load only relevant tool definitions; prefer deterministic CLI/scripts over fragile LLM math/parsing |
| **MCP Integration** | Validate schemas, enforce Streamable HTTP / stdio hygiene, verify auth scopes, treat server metadata as untrusted |
| **Agent Lifecycle** | Spawn specialists only for measurable gain; enforce disjoint file ownership and clean teardown |
| **Execution Topology** | Prefer sequential deterministic steps; parallelize independent read/edit slices safely |
| **State & Checkpointing** | Persist structured progress, git diffs/branches, and reversible snapshots before risky edits |
| **Budgets & Timeouts** | Cap iterations, tokens, tool calls, and wall-clock duration; support cancellation cleanly |
| **Retry & Fallback** | Exponential backoff for transient failures; switch strategy on deterministic errors instead of repeating blindly |
| **Observability** | Record structured logs: mode, actions, tool results, errors, test outcomes, and exit reason |
| **Error Classification** | Distinguish `TRANSIENT`, `INPUT_SCHEMA`, `TOOL_MISSING`, `PERMISSION_DENIED`, `LOGIC_FAILURE`, and `GOAL_CONFLICT` |
| **Safe Rollback** | Keep diffs minimal and scoped; revert cleanly on unrecoverable failure without touching unrelated files |

## 3. Hard Runtime Rules

- Support local and cloud models **only** where the runtime actually provides access.
- Never invent tools, MCP endpoints, permissions, or successful command executions.
- Never modify secrets, credentials, `.env` files, or unrelated workspace files without explicit user authorization.
- Prefer read-only probes first; escalate mutations behind explicit plan/approval gates when risk is high.
