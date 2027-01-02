#!/usr/bin/env python3
"""Minimal zero-dependency bounded single-agent loop demonstrating contracts and stop rules."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable


@dataclass
class AgentResult:
    status: str  # "PASS" | "BUDGET_EXHAUSTED" | "STALLED"
    iterations: int
    output: str
    evidence: list[str] = field(default_factory=list)


def run_bounded_agent(
    objective: str,
    step_fn: Callable[[int, list[str]], tuple[bool, str, str]],
    max_iterations: int = 5,
    same_failure_limit: int = 2,
) -> AgentResult:
    """Execute a bounded Understand -> Act -> Observe -> Verify loop.

    step_fn(iteration, history) -> (passed, observation, failure_signature)
    """
    if max_iterations <= 0:
        raise ValueError("max_iterations must be positive")
    history: list[str] = []
    last_sig = ""
    sig_count = 0

    for iteration in range(1, max_iterations + 1):
        passed, observation, failure_sig = step_fn(iteration, history)
        history.append(f"iter-{iteration}: {observation}")
        if passed:
            return AgentResult(
                status="PASS",
                iterations=iteration,
                output=f"Goal satisfied: {objective}",
                evidence=history,
            )
        if failure_sig and failure_sig == last_sig:
            sig_count += 1
        else:
            last_sig = failure_sig
            sig_count = 1
        if sig_count >= same_failure_limit:
            return AgentResult(
                status="STALLED",
                iterations=iteration,
                output=f"Stopped early due to repeated failure signature: {failure_sig}",
                evidence=history,
            )

    return AgentResult(
        status="BUDGET_EXHAUSTED",
        iterations=max_iterations,
        output=f"Reached max_iterations={max_iterations} without passing verification.",
        evidence=history,
    )


def main() -> int:
    def demo_step(iteration: int, _history: list[str]) -> tuple[bool, str, str]:
        if iteration == 1:
            return False, "Missing required schema field 'goal_id'.", "SCHEMA_MISSING_GOAL_ID"
        return True, "Validated output schema with goal_id present.", ""

    result = run_bounded_agent("Emit valid goal contract", demo_step, max_iterations=4)
    print(f"single-agent status={result.status} iterations={result.iterations} evidence={len(result.evidence)}")
    return 0 if result.status == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
