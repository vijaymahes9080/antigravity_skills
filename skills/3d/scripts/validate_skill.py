#!/usr/bin/env python3
"""Validate the global `3d` Antigravity skill package structure and references."""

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
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\((\./[^)]+)\)")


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

    # Verify all relative markdown links inside SKILL.md resolve to real files
    for rel_link in MARKDOWN_LINK_RE.findall(content):
        target = (skill_root / rel_link).resolve()
        if not target.is_file():
            errors.append(f"Broken relative link in SKILL.md: {rel_link}")

    return errors


def main() -> int:
    skill_root = Path(__file__).resolve().parent.parent
    errors = validate_skill(skill_root)
    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"VALIDATION PASSED: {skill_root}")
    print(f"  - SKILL.md frontmatter and {len(REQUIRED_REFERENCES)} references + {len(REQUIRED_EXAMPLES)} examples verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
