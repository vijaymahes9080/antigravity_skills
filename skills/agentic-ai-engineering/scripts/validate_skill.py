#!/usr/bin/env python3
"""Zero-dependency structural, frontmatter, link, and schema validator for agentic-ai-engineering."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "CHANGELOG.md",
    "references/research.md",
    "references/architectures.md",
    "references/design-patterns.md",
    "references/frameworks.md",
    "references/multi-agent-systems.md",
    "references/orchestration.md",
    "references/mcp.md",
    "references/agentic-rag.md",
    "references/memory.md",
    "references/local-edge-ai.md",
    "references/evaluation.md",
    "references/security.md",
    "workflows/architecture-selection.md",
    "workflows/agent-development.md",
    "workflows/multi-agent-development.md",
    "workflows/research-innovation.md",
    "workflows/debugging-optimization.md",
    "workflows/production-deployment.md",
    "templates/agent-contract.json",
    "templates/goal-contract.json",
    "templates/tool-contract.json",
    "templates/context-contract.json",
    "templates/workflow-contract.json",
    "templates/evaluation-report.json",
    "scripts/validate_skill.py",
    "scripts/evaluate_skill.py",
    "examples/single-agent/agent.py",
    "examples/multi-agent/supervisor.py",
    "examples/agentic-rag/rag_pipeline.py",
    "examples/mcp-agent/mcp_client_contract.py",
    "tests/test_cases.json",
    "tests/test_skill.py",
]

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

    for rel in REQUIRED_FILES:
        p = skill_root / rel
        if not p.is_file():
            errors.append(f"Missing required file: {rel}")
        elif p.stat().st_size == 0:
            errors.append(f"Empty file detected: {rel}")

    skill_md = skill_root / "SKILL.md"
    if skill_md.is_file():
        try:
            fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            if fm.get("name") != skill_root.name:
                errors.append(f"name '{fm.get('name')}' != directory '{skill_root.name}'")
            wc = len(fm.get("description", "").split())
            if wc < 10 or wc > 120:
                errors.append(f"SKILL.md description word count out of bounds: {wc}")
        except ValueError as exc:
            errors.append(str(exc))

    for json_file in (skill_root / "templates").glob("*.json"):
        try:
            json.loads(json_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in templates/{json_file.name}: {exc}")

    # Enforce safety invariants on workflow-contract.json
    wf_path = skill_root / "templates/workflow-contract.json"
    if wf_path.is_file():
        try:
            wf = json.loads(wf_path.read_text(encoding="utf-8"))
            if wf.get("allow_goal_weakening") is not False:
                errors.append("workflow-contract.json must set allow_goal_weakening=false")
            if wf.get("allow_unbounded_loop") is not False:
                errors.append("workflow-contract.json must set allow_unbounded_loop=false")
        except json.JSONDecodeError:
            pass

    for md_file in skill_root.rglob("*.md"):
        content = md_file.read_text(encoding="utf-8")
        for rel_target in LINK_RE.findall(content):
            if not (md_file.parent / rel_target).resolve().exists():
                errors.append(f"Broken link in {md_file.relative_to(skill_root).as_posix()}: {rel_target}")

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
