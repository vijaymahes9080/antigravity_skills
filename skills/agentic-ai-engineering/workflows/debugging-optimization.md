# Debugging & Optimization Workflow

1. **Reproduce Deterministically**: Capture exact failing input, trace ID, tool args, model, and state snapshot.
2. **Classify Failure Layer**:
   - `PROMPT` (ambiguous rule / schema mismatch)
   - `CONTEXT` (missing, stale, noisy, or truncated evidence)
   - `TOOL` (bad schema, timeout, auth, or poisoned output)
   - `ORCHESTRATION` (loop stall, duplicate work, race condition, bad handoff)
   - `MODEL` (insufficient reasoning/tool-calling capability)
   - `SECURITY` (injection, excessive agency, leaked data)
3. **Apply One Minimal Fix**: Change the single root-cause layer rather than patching symptoms across prompts.
4. **Lock Regression Test**: Add the failing case to `tests/` so it cannot silently recur.
5. **Optimize Measured Bottlenecks**: Profile token spend, redundant calls, prompt prefix caching, and model routing before micro-optimizing prose.
