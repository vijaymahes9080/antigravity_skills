# Workflow-to-Skill Mapping & YAML Sanitization Patterns

## 1. Safe YAML Frontmatter Generation Rules

Never interpolate raw Markdown titles directly into unquoted YAML lines:

| Legacy Workflow Text | Broken Frontmatter (Avoid) | Sanitized Skill Frontmatter |
| :--- | :--- | :--- |
| `# API Audit: Check OWASP & Auth` | `description: API Audit: Check OWASP & Auth` *(unquoted colon parse error)* | `description: >-`<br>`  Audit REST/GraphQL APIs for OWASP compliance and auth boundaries.` |
| `Folder: My_Deploy_Flow.md` | `name: My_Deploy_Flow` *(mismatch / underscores)* | Directory `my-deploy-flow/` + `name: my-deploy-flow` |
| `$ARGUMENTS` placeholder inside prompt | Literal `$ARGUMENTS` left unexplained | Explicit input contract + `/grill-me` fallback if arguments omitted |

## 2. Automated Frontmatter & JSON Validator (Stdlib Python)

Run after migration and before archiving `.md` -> `.md.bak`:

```python
import json, pathlib, re, sys

def verify_migrated_skill(skill_dir: pathlib.Path) -> None:
    skill_md = skill_dir / "SKILL.md"
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---", text)
    assert m, f"Missing YAML frontmatter in {skill_md}"
    fm = m.group(1)
    assert re.search(rf"(?m)^name:\s*{re.escape(skill_dir.name)}\s*$", fm), (
        f"YAML name must equal directory name '{skill_dir.name}'"
    )
    assert re.search(r"(?m)^description:\s*\S+", fm), f"Missing description in {skill_md}"

if __name__ == "__main__":
    for arg in sys.argv[1:]:
        verify_migrated_skill(pathlib.Path(arg))
    print("OK: All migrated skills passed frontmatter gate.")
```

## 3. Clean `workflows.json` Pruning & Rollback

- Before editing `workflows.json`, copy it to `workflows.json.bak`.
- Remove only migrated workflow entries; if the remaining list/object is empty, preserve `{}` or `[]` rather than writing an empty 0-byte file.
- **Instant Rollback**: Rename `<name>.md.bak` back to `<name>.md`, restore `workflows.json.bak`, and remove the newly created `<skills_dir>/<name>/` directory (only if created in that migration run).
