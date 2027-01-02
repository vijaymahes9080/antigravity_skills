#!/usr/bin/env python3
"""Deterministic contract & evaluation-report verifier for unified-ai-engineering.

Separates measured structural/contract checks from unmeasured live-LLM benchmarks
so evaluation outputs never fabricate unmeasured performance claims.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_METRICS = [
    "task_completion",
    "goal_alignment",
    "factual_accuracy",
    "context_relevance",
    "instruction_adherence",
    "tool_call_correctness",
    "output_completeness",
    "reliability",
    "reproducibility",
    "token_efficiency",
    "latency",
    "security",
    "recovery_effectiveness",
]

REQUIRED_TIERS = [
    "basic_prompting",
    "prompt_engineering_only",
    "prompt_and_context_engineering",
    "harness_enabled_execution",
    "full_unified_architecture",
]

VALID_STATUSES = {"pass", "fail", "blocked", "unmeasured"}
VALID_MODES = {
    "FAST",
    "STANDARD",
    "DEEP",
    "AGENTIC",
    "MULTI-AGENT",
    "RESEARCH",
    "AUTONOMOUS",
    "VERIFIED",
}


def route_task(
    complexity: str,
    ambiguity: str,
    risk: str,
    needs_tools: bool,
    needs_research: bool,
    parallelizable_slices: int = 1,
    autonomous_authorized: bool = False,
) -> list[str]:
    """Deterministic baseline router implementing workflows/task-router.md."""
    modes: list[str] = []

    if (
        complexity == "low"
        and ambiguity == "low"
        and risk == "low"
        and not needs_tools
        and not needs_research
    ):
        return ["FAST"]

    if needs_research:
        modes.append("RESEARCH")

    if parallelizable_slices >= 3 and needs_tools:
        modes.append("MULTI-AGENT")
    elif needs_tools:
        modes.append("AGENTIC")

    if complexity == "high" or ambiguity == "high":
        modes.append("DEEP")
    elif not modes:
        modes.append("STANDARD")

    if autonomous_authorized and risk != "high":
        modes.append("AUTONOMOUS")

    if risk == "high":
        modes.append("VERIFIED")

    # Preserve order while deduplicating
    return list(dict.fromkeys(modes))


def evaluate_report(report: dict) -> dict:
    """Validate an evaluation report JSON and summarize measured vs unmeasured counts."""
    errors: list[str] = []
    metrics = report.get("metrics")
    tiers = report.get("tier_comparison")

    if not isinstance(metrics, dict):
        errors.append("Missing or non-object 'metrics' field.")
        metrics = {}
    if not isinstance(tiers, dict):
        errors.append("Missing or non-object 'tier_comparison' field.")
        tiers = {}

    measured_pass = 0
    measured_fail = 0
    unmeasured = 0

    for name in REQUIRED_METRICS:
        entry = metrics.get(name)
        if not isinstance(entry, dict):
            errors.append(f"Missing metric entry: {name}")
            continue
        status = entry.get("status")
        measured = entry.get("measured")
        evidence = str(entry.get("evidence", "")).strip()
        if status not in VALID_STATUSES:
            errors.append(f"Metric '{name}' has invalid status: {status!r}")
        if not isinstance(measured, bool):
            errors.append(f"Metric '{name}' must include boolean 'measured'.")
        if measured and status == "unmeasured":
            errors.append(f"Metric '{name}' cannot be measured=true with status='unmeasured'.")
        if not measured and status in {"pass", "fail"}:
            errors.append(
                f"Metric '{name}' claims status='{status}' with measured=false (no fabricated claims)."
            )
        if measured and not evidence:
            errors.append(f"Metric '{name}' is marked measured=true but lacks evidence.")

        if measured and status == "pass":
            measured_pass += 1
        elif measured and status == "fail":
            measured_fail += 1
        else:
            unmeasured += 1

    tier_measured = 0
    tier_unmeasured = 0
    for tier in REQUIRED_TIERS:
        entry = tiers.get(tier)
        if not isinstance(entry, dict):
            errors.append(f"Missing tier_comparison entry: {tier}")
            continue
        if entry.get("status") == "unmeasured":
            tier_unmeasured += 1
        elif entry.get("status") in {"pass", "fail"}:
            tier_measured += 1
        else:
            errors.append(f"Tier '{tier}' has invalid status: {entry.get('status')!r}")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "summary": {
            "measured_pass": measured_pass,
            "measured_fail": measured_fail,
            "unmeasured_metrics": unmeasured,
            "tier_measured": tier_measured,
            "tier_unmeasured": tier_unmeasured,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate an evaluation-report.json file.")
    parser.add_argument(
        "--input",
        default="templates/evaluation-report.json",
        help="Path to evaluation-report.json",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON output.",
    )
    args = parser.parse_args(argv)

    path = Path(args.input)
    if not path.is_file():
        print(f"ERROR: Report file not found: {path}", file=sys.stderr)
        return 2

    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"ERROR: Invalid JSON in {path}: {exc}", file=sys.stderr)
        return 2

    result = evaluate_report(report)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        s = result["summary"]
        print(
            f"EVAL REPORT {'VALID' if result['valid'] else 'INVALID'}: "
            f"measured_pass={s['measured_pass']}, measured_fail={s['measured_fail']}, "
            f"unmeasured={s['unmeasured_metrics']}, tiers_measured={s['tier_measured']}/{len(REQUIRED_TIERS)}"
        )
        for err in result["errors"]:
            print(f"  - {err}", file=sys.stderr)

    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
