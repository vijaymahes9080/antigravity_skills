# Execution Workflow

Use for `STANDARD`, `AGENTIC`, `MULTI-AGENT`, and `AUTONOMOUS` modes.

## Steps

1. **Discover Actual Capabilities (Read-Only)**
   - Inspect workspace state (`git status`, manifests, existing tests, configs).
   - Confirm available tools, MCP servers, runtimes, and permissions before planning.
2. **Compile Goal & Plan**
   - Populate [goal-contract.json](../templates/goal-contract.json) for non-trivial tasks.
   - Surface conflicts or ambiguous requirements before mutating files.
   - Populate [execution-plan.json](../templates/execution-plan.json) with stages, budgets, checkpoints, and rollback strategy.
3. **Prepare Minimal Trusted Context**
   - Apply [context-engineering.md](../references/context-engineering.md): select relevant files only, deduplicate, redact secrets, tag provenance and trust level.
4. **Compile Adaptive Prompt**
   - Match [prompt-template.md](../templates/prompt-template.md) complexity to the selected mode.
5. **Execute Bounded Loop**
   - Cycle: `Understand → Plan → Execute → Observe → Evaluate → Diagnose → Correct → Verify → Complete`.
   - Enforce disjoint file ownership when parallelizing across specialists.
   - Keep diffs minimal and strictly scoped to the goal contract.
6. **Diagnose & Recover**
   - Classify errors (`TRANSIENT`, `INPUT_SCHEMA`, `TOOL_MISSING`, `PERMISSION_DENIED`, `LOGIC_FAILURE`, `GOAL_CONFLICT`).
   - Do not repeat identical failing actions more than twice; switch strategy or escalate.
7. **Hand Off to Verification**
   - Run [verification-workflow.md](./verification-workflow.md) before declaring completion.

## Exit Gate
- Deliverable matches scope and acceptance criteria.
- Zero unauthorized edits to secrets, credentials, `.env`, or unrelated files.
- Verified evidence recorded (exact commands/outputs, not assumptions).
