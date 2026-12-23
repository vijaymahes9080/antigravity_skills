#!/usr/bin/env python3
"""Validate the `3d` Antigravity skill package structure, links, and completeness."""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_REFERENCES = [
    "rendering-architecture.md",
    "threejs-and-webgpu.md",
    "gaussian-splatting-and-spatial-web.md",
    "3d-portfolio-and-storytelling.md",
    "blender-and-procedural-3d.md",
    "optical-illusion-laboratory.md",
    "shaders-materials-lighting.md",
    "physics-and-animation.md",
    "ai-3d-generation.md",
    "immersive-web-experiences.md",
    "performance-accessibility.md",
    "digital-twins-and-visualization.md",
    "prompt-engineering.md",
]

REQUIRED_EXAMPLES = [
    "interactive-product-viewer.md",
    "anamorphic-illusion.md",
    "procedural-environment.md",
    "immersive-landing-page.md",
]

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`]+`")
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _check_relative_links(md_path: Path, skill_root: Path, errors: list[str]) -> set[Path]:
    """Validate relative markdown links inside `md_path` and return resolved targets."""
    raw = md_path.read_text(encoding="utf-8")
    stripped = INLINE_CODE_RE.sub("", FENCED_CODE_RE.sub("", raw))
    resolved_targets: set[Path] = set()

    for href in MARKDOWN_LINK_RE.findall(stripped):
        clean_href = href.split("#", 1)[0].strip()
        if not clean_href or clean_href.startswith(("http://", "https://", "mailto:")):
            continue
        target = (md_path.parent / clean_href).resolve()
        if not target.is_file():
            rel_src = md_path.relative_to(skill_root).as_posix()
            errors.append(f"Broken relative link in {rel_src}: {href}")
        else:
            resolved_targets.add(target)

    return resolved_targets


def validate_skill(skill_root: Path) -> list[str]:
    """Return a list of validation errors; empty list means all checks passed."""
    errors: list[str] = []

    skill_md = skill_root / "SKILL.md"
    if not skill_md.is_file():
        return [f"Missing required file: {skill_md}"]

    content = skill_md.read_text(encoding="utf-8")
    if not content.strip():
        errors.append("SKILL.md is empty")

    fm_match = FRONTMATTER_RE.match(content)
    if not fm_match:
        errors.append("SKILL.md missing valid YAML frontmatter delimited by ---")
    else:
        fm_text = fm_match.group(1)
        if not re.search(r"^name:\s*3d\s*$", fm_text, re.MULTILINE):
            errors.append("Frontmatter must declare `name: 3d`")
        if not re.search(r"^description:\s*\S+", fm_text, re.MULTILINE):
            errors.append("Frontmatter must declare a non-empty `description`")

    for ref in REQUIRED_REFERENCES:
        path = skill_root / "references" / ref
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"Missing or empty reference: {path}")

    for ex in REQUIRED_EXAMPLES:
        path = skill_root / "examples" / ex
        if not path.is_file() or path.stat().st_size == 0:
            errors.append(f"Missing or empty example: {path}")

    skill_links = _check_relative_links(skill_md, skill_root, errors)

    # Dynamically verify every .md file in references/ and examples/ is non-empty,
    # linked from SKILL.md, and has zero broken relative links of its own.
    ref_files = sorted((skill_root / "references").glob("*.md"))
    ex_files = sorted((skill_root / "examples").glob("*.md"))

    for doc in [*ref_files, *ex_files]:
        if doc.stat().st_size == 0:
            errors.append(f"Empty markdown doc: {doc.relative_to(skill_root).as_posix()}")
        if doc.resolve() not in skill_links:
            errors.append(
                f"Unlinked doc in SKILL.md: {doc.relative_to(skill_root).as_posix()}"
            )
        _check_relative_links(doc, skill_root, errors)

    return errors


def main() -> int:
    skill_root = Path(__file__).resolve().parent.parent
    errors = validate_skill(skill_root)
    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    ref_count = len(list((skill_root / "references").glob("*.md")))
    ex_count = len(list((skill_root / "examples").glob("*.md")))
    print(f"VALIDATION PASSED: {skill_root}")
    print(
        f"  - SKILL.md frontmatter, link integrity, and {ref_count} references + {ex_count} examples verified."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
