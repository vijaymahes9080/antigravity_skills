# Multi-Agent Systems & A2A Coordination

Multi-agent complexity must earn its keep: **only spawn specialist agents when parallel execution, context isolation, or distinct permission scopes deliver measurable gains over a single agent.**

## 1. Specialist Role Catalog (Activate On Demand)

- **Supervisor / Coordinator** — Decomposes goal, assigns subgoals, tracks DAG dependencies, consolidates outputs, detects duplication/drift.
- **Goal / Planning** — Produces verifiable goal contract & subgoal dependency graph.
- **Research / Context / RAG** — Gathers grounded primary sources, filters/compresses context packets.
- **Architecture / Coding / Tool Execution** — Designs boundaries, writes scoped diffs, runs typed tools.
- **Data Analysis / Optimization** — Profiles metrics, runs deterministic calculations, proposes deltas.
- **Testing / Security Review / Critic / Verification** — Independent fresh-context audits, negative/adversarial tests.
- **Documentation / Deployment** — Produces release notes, runbooks, CI/CD configs behind approval gates.

## 2. Structured Inter-Agent Message Contract

Every delegated message and response must carry typed fields (see [templates/agent-contract.json](../templates/agent-contract.json)):
- `agent_id` & `role` (identity + allowed tool scope)
- `task_id` & `parent_goal_id`
- `input_refs` (minimal curated context pointers — **not** raw full chat transcripts)
- `owned_paths` (disjoint write ownership to prevent race/merge conflicts)
- `required_output` (exact artifact/schema expected)
- `status` (`pending` | `in_progress` | `completed` | `failed` | `blocked` | `escalated`)
- `evidence_refs` (paths, URLs, test outputs, hashes)
- `error` (classified error code + message if failing)
- `verification_status` (`unverified` | `pass` | `fail`)

## 3. Agent2Agent (A2A) Protocol Integration

Pair **MCP** and **A2A** cleanly:
- **MCP**: Connects an agent **downward** to tools, resources, prompts, and databases.
- **A2A** (Linux Foundation / Agentic AI Foundation): Connects an agent **outward** to other autonomous agents across frameworks and languages using:
  - **Agent Cards** advertising identity, skills, schemas, and auth requirements.
  - **JSON-RPC 2.0 over HTTP** + optional **SSE** streaming for long-running task updates.
  - Opaque internal state (agents collaborate via typed tasks/artifacts without leaking private prompts/memory).

## 4. Conflict Resolution & Failure Propagation

- **Write conflicts**: Prevent upfront via disjoint `owned_paths` or single-writer blackboard slots.
- **Output disagreements**: Resolve using deterministic tests/evidence first; escalate unresolved value trade-offs to the user.
- **Duplicate work**: Supervisor deduplicates subgoals by artifact/path fingerprint before dispatch.
- **Failure propagation**: Bounded retry → fallback specialist or simpler path → clean escalation (never silent swallow).
