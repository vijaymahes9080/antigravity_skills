#!/usr/bin/env python3
"""Zero-dependency structural, frontmatter, link, and schema validator for unified-ai-engineering."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_DIRS = ["references", "workflows", "templates", "scripts", "tests"]
REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "references/research.md",
    "references/prompt-engineering.md",
    "references/context-engineering.md",
    "references/harness-engineering.md",
    "references/loop-engineering.md",
    "references/goal-engineering.md",
    "references/architecture.md",
    "references/security.md",
    "workflows/task-router.md",
    "workflows/research-workflow.md",
    "workflows/execution-workflow.md",
    "workflows/verification-workflow.md",
    "templates/prompt-template.md",
    "templates/context-contract.json",
    "templates/goal-contract.json",
    "templates/execution-plan.json",
    "templates/evaluation-report.json",
    "scripts/validate_skill.py",
    "scripts/evaluate.py",
    "tests/test_cases.json",
    "tests/test_skill.py",
]

REQUIRED_TEMPLATE_KEYS = {
    "templates/context-contract.json": [
        "schema_version",
        "context_id",
        "token_budget",
        "items",
        "trust_separation",
    ],
    "templates/goal-contract.json": [
        "schema_version",
        "goal_id",
        "primary_objective",
        "user_intent",
        "deliverables",
        "scope",
        "acceptance_criteria",
        "risk_boundaries",
        "resource_budgets",
        "completion_condition",
    ],
    "templates/execution-plan.json": [
        "schema_version",
        "plan_id",
        "goal_id",
        "mode",
        "budgets",
        "stages",
        "loop_policy",
        "rollback_strategy",
    ],
    "templates/evaluation-report.json": [
        "schema_version",
        "report_id",
        "metrics",
        "tier_comparison",
    ],
}

LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)#]+|\.\./[^)#]+)\)")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.DOTALL)
    if not match:
        raise ValueError("Missing or malformed YAML frontmatter block in SKILL.md")
    data: dict[str, str] = {}
    current_key: str | None = None
    for raw_line in match.group(1).splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        if raw_line.startswith((" ", "\t")) and current_key:
            data[current_key] = (data[current_key] + " " + line.strip()).strip()
        elif ":" in line:
            key, val = line.split(":", 1)
            key = key.strip()
            val = val.strip()
            if val in (">-", ">", "|", "|-"):
                val = ""
            data[key] = val.strip('"').strip("'")
            current_key = key
    return data


def validate_skill(skill_root: Path) -> list[str]:
    errors: list[str] = []

    if not skill_root.is_dir():
        return [f"Skill root does not exist: {skill_root}"]

    for rel_dir in REQUIRED_DIRS:
        if not (skill_root / rel_dir).is_dir():
            errors.append(f"Missing required directory: {rel_dir}")

    for rel_file in REQUIRED_FILES:
        file_path = skill_root / rel_file
        if not file_path.is_file():
            errors.append(f"Missing required file: {rel_file}")
        elif file_path.stat().st_size == 0:
            errors.append(f"Empty file detected: {rel_file}")

    skill_md = skill_root / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        try:
            fm = parse_frontmatter(text)
            if fm.get("name") != skill_root.name:
                errors.append(
                    f"SKILL.md frontmatter name '{fm.get('name')}' != directory name '{skill_root.name}'"
                )
            desc = fm.get("description", "")
            if len(desc.split()) < 10:
                errors.append("SKILL.md description is too short (<10 words).")
            if len(desc.split()) > 120:
                errors.append(f"SKILL.md description is too long ({len(desc.split())} words > 120).")
        except ValueError as exc:
            errors.append(str(exc))

    # Validate JSON templates and required keys
    for rel_json, required_keys in REQUIRED_TEMPLATE_KEYS.items():
        json_path = skill_root / rel_json
        if not json_path.is_file():
            continue
        try:
            payload = json.loads(json_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel_json}: {exc}")
            continue
        for key in required_keys:
            if key not in payload:
                errors.append(f"Missing key '{key}' in {rel_json}")

    # Validate execution plan safety invariants
    plan_path = skill_root / "templates/execution-plan.json"
    if plan_path.is_file():
        try:
            plan = json.loads(plan_path.read_text(encoding="utf-8"))
            if plan.get("loop_policy", {}).get("allow_goal_weakening") is not False:
                errors.append("templates/execution-plan.json must set allow_goal_weakening=false")
            max_iter = plan.get("budgets", {}).get("max_iterations", 0)
            if not isinstance(max_iter, int) or max_iter <= 0:
                errors.append("templates/execution-plan.json must define positive integer max_iterations")
        except json.JSONDecodeError:
            pass

    # Validate context contract trust separation
    ctx_path = skill_root / "templates/context-contract.json"
    if ctx_path.is_file():
        try:
            ctx = json.loads(ctx_path.read_text(encoding="utf-8"))
            if ctx.get("trust_separation", {}).get("enforce_delimiter_isolation") is not True:
                errors.append(
                    "templates/context-contract.json must enforce_delimiter_isolation=true"
                )
        except json.JSONDecodeError:
            pass

    # Validate relative markdown links across all .md files
    for md_file in skill_root.rglob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        for rel_target in LINK_RE.findall(content):
            resolved = (md_file.parent / rel_target).resolve()
            if not resolved.exists():
                rel_md = md_file.relative_to(skill_root).as_posix()
                errors.append(f"Broken relative link in {rel_md}: {rel_target}")

    return errors


def main(argv: list[str] | None = None) -> int:
    root = Path(argv[0]).resolve() if argv else Path(__file__).resolve().parent.parent
    errors = validate_skill(root)
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1
    print(f"VALIDATION PASSED: {root.name} ({len(REQUIRED_FILES)} required files, links, schemas OK)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
