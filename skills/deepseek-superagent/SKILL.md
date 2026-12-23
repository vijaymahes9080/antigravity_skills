---
name: deepseek-superagent
description: >-
  Autonomous task planning, role-separated execution, and policy-governed engineering
  derived from DeepSeek SuperAgent. Use this skill when executing complex multi-step
  software engineering tasks, decomposing user tickets into isolated work items,
  enforcing mandate-based scope boundaries, tracking execution lifecycle states,
  and requiring explicit human approval checkpoints before destructive operations.
---

# DeepSeek SuperAgent: Mandate-Governed Autonomous Engineering

> **Attribution & Provenance**: Adapted from [`deepseek-ai/dsh-superagent-prototype`](https://github.com/deepseek-ai/dsh-superagent-prototype) (MIT). Independent skill, not an official DeepSeek product.

## 1. Core Mental Model: The Mandate as an Immutable Capability Token
In long-horizon agentic engineering, the primary failure mode is not syntax error—it is **unauthorized scope expansion**. Treat a ticket's **Mandate** as a cryptographic capability token issued at intake:
- **Context Subscriptions are Read-Only**: Linking to upstream PRs, issues, or adjacent modules grants observability, never write authorization.
- **Orchestrator vs. Worker Separation**: The Orchestrator evaluates triggers (`Eval = Gate + Assessment`), binds the Mandate, and assigns an isolated Worker (`Workspace: 'branch'` or `'share'`). The Worker executes inside that boundary and cannot self-authorize a wider mandate.
- **State Machine Discipline**: Every ticket sits in exactly one operational stage (`working / queued` -> `working / active` -> `person / review` | `person / answer` | `person / blocked` | `person / failed` -> `ended / completed` | `ended / dropped`) as specified in [references/architecture.md](references/architecture.md).

## 2. Activation Scope & Exclusions
- **Activate on**: Multi-step engineering tickets requiring strict scope boundaries, isolated parallel worker dispatch, explicit lifecycle tracking, or human-in-the-loop safety gates.
- **Do NOT**: Self-approve destructive migrations, credential edits, force-pushes, or unrequested architectural rewrites; never silently invent requirements when an API or schema fork appears.

## 3. Execution Pipeline & Reference Routing
Execute in strict phase order, loading deep specifications on demand:
1. **Intake & Mandate Binding**: Inspect `AGENTS.md`, `README.md`, build manifests, and `git status -s`. Bind Explicit vs. Inferred Mandate and confirm in <= 30 words.
2. **Isolated Worker Setup**: Dispatch worker in an isolated git branch or subagent worktree (`invoke_subagent` with `Workspace: 'branch'` or `'share'`); follow [references/execution-workflow.md](references/execution-workflow.md).
3. **Surgical Implementation**: Trace symbols before editing; touch only files within the Mandate; avoid drive-by formatting or unrelated refactors.
4. **Safety Checkpoint Evaluation**: Pause with **one concrete question** before any high-risk operation (file/table deletion, `.env`/secret access, external dependency install, prod infra/migration, `git push --force`/`reset --hard`, or merging/deploying) per [references/safety-and-authorization.md](references/safety-and-authorization.md).
5. **4-Tier Verification Ladder**: Run static/type checks -> regression suite -> targeted new test -> `git diff` cleanliness audit per [references/verification.md](references/verification.md), then report `ready`, `blocked`, `failed`, or `dropped` honestly.

```powershell
# Pre-flight isolation & post-edit diff cleanliness audit
git status -s; git branch -vv
git diff --stat
```

## 4. Production Failure Modes (Lessons from Autonomous Runs)
1. **Mandate Creep via Context Subscriptions**: A worker reading a linked GitHub issue notices a "nice-to-have" refactor outside its module and modifies shared utilities. *Fix*: Trigger formal **Handback** (`blocked` with 1-sentence rationale) whenever a fix crosses the bound component boundary.
2. **Retry-Spiral Thrashing**: An agent fails a build check and burns 15 turns making increasingly speculative edits. *Fix*: Hard-cap autonomous remediation loops at **3 attempts**; on attempt 3 failure, transition to `person / failed` with exact error output and attempted hypotheses.
3. **Context-Window Rot in Long Horizons**: Over 30+ tool calls, initial ticket constraints fall out of attention. *Fix*: Re-pin the immutable Mandate summary and file-ownership list before finalizing edits and re-verify against the 4-tier verification ladder.
4. **Idempotence Failure on Duplicate Triggers**: Repeated webhook/CI events spawn duplicate parallel workers editing the same branch. *Fix*: Merge triggers at the `Thread` level into a single evaluation batch before dispatching an `Assignment`.
5. **Auto-Merge Gate Erosion**: Relying on "tests passed" to merge massive or schema-breaking PRs. *Fix*: Enforce all 4 auto-merge invariants (< 200 net LOC, 100% CI green, zero public API/DB schema changes, explicit authorized approval)—otherwise hold at `person / review`.
6. **Dirty Worktree Leakage**: Leaving untracked scratch scripts or debug logs in `git status`. *Fix*: Run Tier-4 `git diff` audit and verify zero stray prints, secrets, or temp artifacts before reporting `ready`.

## 5. `/grill-me`, `/learn`, `/boost` & Skill Orchestration
- **`/grill-me` (Mandate Clarification)**: When intake reveals an underspecified requirement or breaking interface fork, stop immediately and ask **one question at a time** with a recommended default—never bury blockers inside a 500-word status update.
- **`/learn` (Post-Ticket Policy Hardening)**: When a worker hits an unexpected repo-specific hazard (e.g., hidden codegen step, flaky integration fixture, undocumented env var), capture it via `/learn` into `AGENTS.md` or a targeted test gate so future mandates inherit the safeguard.
- **`/boost` (Deep Triage Inside Bounded Retries)**: If remediation attempt 1–2 hits an intricate concurrency bug or opaque compiler/runtime failure, escalate into `/boost` to isolate root cause before burning attempt 3.
- **`/automatic-choose-skills` Hand-Offs**: Pair with `task-decomposition` for DAG breakdown of large epics, `google-elephant-goldfish` when a ticket requires an RFC/spec before coding, `root-cause-debugging` for stubborn failures, and `git-release-prep` for clean branch/release finalization.

## 6. 2026–2040 Verification Standard
- Every `ready` report includes verbatim command evidence for Tier 1 (types/lint), Tier 2 (existing tests), Tier 3 (new regression test), and Tier 4 (`git diff --stat` + safety gate confirmation).
- Never claim unexecuted checks passed; never mask a partial draft as `ready`.
