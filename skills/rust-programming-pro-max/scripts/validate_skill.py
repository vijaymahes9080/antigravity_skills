#!/usr/bin/env python3
"""Zero-dependency validator for rust-programming-pro-max skill structure.

Checks:
1. SKILL.md exists with valid YAML frontmatter (`name` and `description`).
2. Frontmatter `name` matches the skill directory name verbatim.
3. Required files exist (agents/openai.yaml, 6 references/*.md).
4. All relative markdown links in SKILL.md and references/*.md resolve.
5. Python scripts under scripts/ compile cleanly with py_compile.
"""
from __future__ import annotations

import argparse
import py_compile
import re
import sys
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "agents/openai.yaml",
    "references/rust-language.md",
    "references/ownership-memory.md",
    "references/systems-architecture.md",
    "references/performance-engineering.md",
    "references/embedded-ffi.md",
    "references/testing-security.md",
]

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def parse_frontmatter(text: str) -> dict[str, str]:
    match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, flags=re.DOTALL)
    if not match:
        return {}
    block = match.group(1)
    result: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []

    def flush():
        if current_key is not None:
            result[current_key] = " ".join(s.strip() for s in buf).strip()

    for line in block.splitlines():
        if re.match(r"^[A-Za-z0-9_-]+:\s*", line):
            flush()
            key, val = line.split(":", 1)
            current_key = key.strip()
            val = val.strip()
            buf = [] if val in (">", ">-", "|", "|-", "") else [val.strip("'\"")]
        elif current_key is not None and (line.startswith(" ") or line.startswith("\t")):
            buf.append(line.strip())
    flush()
    return result


def validate(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    if not skill_dir.is_dir():
        return [f"Skill directory does not exist: {skill_dir}"]

    for rel in REQUIRED_FILES:
        if not (skill_dir / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    skill_md = skill_dir / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        name = fm.get("name", "")
        desc = fm.get("description", "")
        if not name:
            errors.append("SKILL.md frontmatter missing 'name'")
        elif name != skill_dir.name:
            errors.append(f"Frontmatter name '{name}' != directory name '{skill_dir.name}'")
        elif not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
            errors.append(f"Frontmatter name '{name}' must be lowercase hyphenated")
        if not desc:
            errors.append("SKILL.md frontmatter missing 'description'")
        elif len(desc.split()) > 100:
            errors.append(f"SKILL.md description is too long ({len(desc.split())} words; keep <= 100)")

    openai_yaml = skill_dir / "agents/openai.yaml"
    if openai_yaml.is_file():
        ytext = openai_yaml.read_text(encoding="utf-8")
        for required_key in ("display_name:", "short_description:", "default_prompt:", "allow_implicit_invocation:"):
            if required_key not in ytext:
                errors.append(f"agents/openai.yaml missing key '{required_key}'")

    md_files = [skill_dir / "SKILL.md"] + sorted((skill_dir / "references").glob("*.md"))
    for md in md_files:
        if not md.is_file():
            continue
        content = md.read_text(encoding="utf-8")
        for raw_target in LINK_RE.findall(content):
            target = raw_target.strip().split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            resolved = (md.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"Broken relative link in {md.relative_to(skill_dir)}: {raw_target}")

    for py_file in sorted((skill_dir / "scripts").glob("*.py")):
        try:
            py_compile.compile(str(py_file), doraise=True)
        except py_compile.PyCompileError as exc:
            errors.append(f"Python syntax error in {py_file.name}: {exc}")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an AI programming skill directory.")
    parser.add_argument("skill_dir", nargs="?", default=".", help="Path to skill directory")
    args = parser.parse_args()

    skill_dir = Path(args.skill_dir).resolve()
    errors = validate(skill_dir)
    if errors:
        print(f"VALIDATION FAILED ({len(errors)} error(s)):")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"VALIDATION PASSED: {skill_dir.name}")
    for rel in REQUIRED_FILES:
        size = (skill_dir / rel).stat().st_size
        print(f"  [OK] {rel} ({size} bytes)")
    scripts = sorted((skill_dir / "scripts").glob("*.py"))
    for sc in scripts:
        print(f"  [OK] scripts/{sc.name} ({sc.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
