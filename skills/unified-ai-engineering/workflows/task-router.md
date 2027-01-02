# Adaptive Task Router Workflow

Classify every incoming task using the 9 dimensions below, then pick the **minimum sufficient execution mode**. Do not default to maximum complexity.

## 1. Classification Dimensions

| Dimension | Low | Medium | High |
| :--- | :--- | :--- | :--- |
| **Complexity** | Single concept/edit | Multi-file or multi-step | Cross-system / architectural |
| **Ambiguity** | Clear, exact spec | Minor gaps inferable from repo | Material trade-offs / missing intent |
| **Domain** | General knowledge | Single specialist domain | Multi-domain integration |
| **Risk** | Read-only / reversible | Local code/doc edits | Prod, security, auth, secrets, irreversible |
| **Accuracy Need** | Approximate ok | Must be technically correct | Strict evidence / formal / zero-regression |
| **Context Size** | Fits in prompt easily | Targeted files/docs | Large repo / multi-source retrieval |
| **Tool Needs** | None | Read/search/run checks | Multi-tool, MCP, browser, or sandbox |
| **Cost/Latency** | Instant / cheap | Balanced | Worth deeper compute & verification |
| **Verification Need** | Self-evident | Basic test/lint check | Independent evaluator + negative tests |

## 2. Mode Selection Rules

1. **`FAST`**: Low complexity, low risk, no tools needed → Answer directly. Skip goal/context/harness templates.
2. **`STANDARD`**: Low-to-medium complexity, clear scope, targeted context → Quick check of workspace/facts, single structured pass, concise verification.
3. **`DEEP`**: High complexity or trade-offs, low-to-medium tool need → Compile `goal-contract.json`, decompose subgoals, surface conflicts, run structured critique.
4. **`AGENTIC`**: Requires live tools, edits, commands, or MCP calls → Probe runtime capabilities, compile `execution-plan.json`, enforce bounded loop + verification.
5. **`MULTI-AGENT`**: 3+ truly independent slices with disjoint file ownership and clear parallel gain → Use supervisor + focused specialists with isolated context handoffs.
6. **`RESEARCH`**: Truth depends on external specs, papers, APIs, or current facts → Follow [research-workflow.md](./research-workflow.md).
7. **`AUTONOMOUS`**: Long-running bounded goal inside explicitly authorized scope → Require checkpoints, explicit budgets, anti-stall detection, and HITL escalation triggers.
8. **`VERIFIED`**: High risk, security-sensitive, or release-critical → Always pair with [verification-workflow.md](./verification-workflow.md).

## 3. Valid Mode Combinations

Common lean combinations:
- `STANDARD` + `VERIFIED` (small security-sensitive patch)
- `DEEP` + `RESEARCH` (architecture decision grounded in current specs)
- `AGENTIC` + `VERIFIED` (multi-file implementation with automated tests)
- `DEEP` + `MULTI-AGENT` + `VERIFIED` (large parallel refactor with independent review)

## 4. Escalation Rule

Start at the lowest justified mode. Escalate **only** when observed evidence demands it (e.g., `STANDARD` discovers conflicting requirements → escalate to `DEEP`; single edit fails tests repeatedly → escalate to `AGENTIC` with structured diagnosis).
