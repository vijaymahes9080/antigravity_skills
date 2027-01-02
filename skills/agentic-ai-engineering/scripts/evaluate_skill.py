#!/usr/bin/env python3
"""Deterministic 13-mode architecture router & evaluation-report verifier."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

VALID_MODES = {
    "DIRECT",
    "SINGLE",
    "TOOL",
    "RAG",
    "WORKFLOW",
    "SUPERVISOR",
    "MULTI",
    "RESEARCH",
    "AUTONOMOUS",
    "DISTRIBUTED",
    "EDGE",
    "HYBRID",
    "VERIFIED",
}

VALID_STATUSES = {"pass", "fail", "blocked", "unmeasured"}


def select_architecture(
    needs_llm: bool,
    needs_tools: bool = False,
    needs_rag: bool = False,
    explicit_dag: bool = False,
    specialist_roles: int = 1,
    distributed: bool = False,
    edge_local: bool = False,
    needs_research: bool = False,
    autonomous_authorized: bool = False,
    high_risk: bool = False,
) -> list[str]:
    if not needs_llm:
        return ["DIRECT"]

    modes: list[str] = []
    if edge_local:
        modes.append("EDGE")
    if distributed:
        modes.append("DISTRIBUTED")
    if needs_research:
        modes.append("RESEARCH")
    if needs_rag:
        modes.append("RAG")
    if specialist_roles >= 3:
        modes.append("SUPERVISOR")
    elif specialist_roles == 2:
        modes.append("MULTI")
    if explicit_dag:
        modes.append("WORKFLOW")
    elif needs_tools and not modes:
        modes.append("TOOL")
    if not modes:
        modes.append("SINGLE")
    if autonomous_authorized and not high_risk:
        modes.append("AUTONOMOUS")
    if high_risk:
        modes.append("VERIFIED")
    return list(dict.fromkeys(modes))


def evaluate_report(report: dict) -> dict:
    errors: list[str] = []
    metrics = report.get("metrics")
    if not isinstance(metrics, dict) or not metrics:
        return {"valid": False, "errors": ["Missing or empty 'metrics' object."], "summary": {}}

    measured_pass = measured_fail = unmeasured = 0
    for name, entry in metrics.items():
        if not isinstance(entry, dict):
            errors.append(f"Metric '{name}' must be an object.")
            continue
        status = entry.get("status")
        measured = entry.get("measured")
        evidence = str(entry.get("evidence", "")).strip()
        if status not in VALID_STATUSES:
            errors.append(f"Metric '{name}' invalid status: {status!r}")
        if not isinstance(measured, bool):
            errors.append(f"Metric '{name}' must include boolean 'measured'.")
        if not measured and status in {"pass", "fail"}:
            errors.append(f"Metric '{name}' claims '{status}' with measured=false.")
        if measured and status == "pass" and not evidence:
            errors.append(f"Metric '{name}' marked measured pass without evidence.")
        if measured and status == "pass":
            measured_pass += 1
        elif measured and status == "fail":
            measured_fail += 1
        else:
            unmeasured += 1

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "summary": {
            "measured_pass": measured_pass,
            "measured_fail": measured_fail,
            "unmeasured": unmeasured,
        },
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="templates/evaluation-report.json")
    args = parser.parse_args(argv)
    path = Path(args.input)
    if not path.is_file():
        print(f"ERROR: Report not found: {path}", file=sys.stderr)
        return 2
    report = json.loads(path.read_text(encoding="utf-8"))
    result = evaluate_report(report)
    s = result["summary"]
    print(
        f"EVAL REPORT {'VALID' if result['valid'] else 'INVALID'}: "
        f"measured_pass={s.get('measured_pass', 0)}, measured_fail={s.get('measured_fail', 0)}, "
        f"unmeasured={s.get('unmeasured', 0)}"
    )
    for err in result["errors"]:
        print(f"  - {err}", file=sys.stderr)
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
