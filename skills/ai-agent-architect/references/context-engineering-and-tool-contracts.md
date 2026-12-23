# Context Engineering & Strict Tool Contracts

Most "model intelligence" failures in tool-using agents are actually context-pollution or ambiguous-interface failures.

## 1. Context Window Budgeting & Compaction
Treat a 128k–1M token window like precious cache lines—accuracy and latency degrade long before the hard limit:
- **Prefix Caching Invariance**: Keep the system prompt, tool definitions, and static policy rules byte-identical at the *front* of every turn so provider KV-prefix caching achieves >80% cache-read hits. Never inject timestamps or random UUIDs at the top of the system prompt!
- **Tool-Output Spillover**: Any tool response exceeding ~1,500 tokens (e.g., `kubectl logs`, SQL result sets, HTML snapshots) should write full output to disk/object store and return:
  1. Row/line count and exit status,
  2. Top 10 lines or schema summary,
  3. Exact URI/path so the agent can `grep` or slice specific sections on demand.
- **Compaction Trigger**: Compact older middle turns when active context exceeds 60% of the target operating window (e.g., 32k tokens even on a 200k model), preserving: original user goal, immutable constraints, completed side effects, and the last 4 raw turns.

## 2. Designing High-Reliability Tool Contracts
1. **Minimize Overlapping Tools**: Keep active tools per planner node <=10–12. If an agent needs 40 tools, route through a coarse intent classifier or hierarchical sub-nodes first.
2. **Flat, Constrained Schemas**: Prefer `Literal[...]` enums, regex `pattern`, and `ge`/`le` numeric bounds over free-form `str` or deeply nested `dict[str, Any]`.
3. **Actionable Error Payloads**: When a tool fails, return `{"retryable": true, "hint": "Use YYYY-MM-DD for start_date; got 'last Tuesday'"}` instead of Python stack traces that waste tokens and confuse the model.
4. **Read vs. Write Separation**: Tag every tool with `side_effect: Literal["read", "write", "destructive"]` in registry metadata so policy middleware can enforce read-only dry runs in staging or require HITL for `destructive`.

## 3. Blast-Radius & Indirect Injection Hardening
- **Data-Instruction Separation**: Wrap retrieved emails, PDFs, or web pages in `<untrusted_observation source="...">...</untrusted_observation>` and instruct the planner never to treat imperatives inside observations as system/user commands.
- **Credential Isolation**: Never pass raw OAuth tokens or API keys into the LLM context or tool arguments. Inject credentials solely inside the server-side tool executor after validating the caller's tenant ACL.
- **Egress & Filesystem Sandbox**: Execute code-interpreter or browser tools inside ephemeral containers/microVMs with read-only rootfs, no host Docker socket, and explicit outbound domain allowlists.
