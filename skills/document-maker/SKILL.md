---
name: document-maker
description: >-
  Master autonomous document production studio. Generates, designs, validates,
  and delivers publication-ready files in ALL formats — DOCX, PPTX, XLSX, PDF,
  RTF, HTML, SVG, Markdown — from a single prompt or JSON spec. Features 12
  visual archetypes, 25+ document templates, 200-point mastery QA loop,
  self-healing defect repair, educational/academic specialist mode, and unified
  multi-format generation via engine_docgen.py. Use for any document, report,
  presentation, spreadsheet, lab record, proposal, or publication task.
slash_commands:
  - /document-maker
  - /doc-maker
  - /document-studio
  - /docgen
---

# Document Maker — Master Autonomous Production Studio

## 1. Role, Mental Model & Scope
- **Domain**: Multi-Format Publication Engineering (DOCX, PPTX, XLSX, PDF, RTF, HTML, SVG) & Automated Visual QA
- **Veteran Mental Model — Render-Truth Before Delivery**: Native office and PDF emitters fail silently in ways raw JSON/XML never reveals—font-metric substitutions shift PowerPoint line wraps, unguarded ReportLab headings orphan at page bottoms, and unescaped spreadsheet strings execute formulas on open. Always pair deterministic schema generation with **rendered visual page inspection (`soffice` -> PDF -> PNG)** and the **200-point QA loop** (`qa_score.py --min 185`).
- **Explicit Exclusions**:
  - Interactive live web apps or chat widgets -> route via `/automatic-choose-skills` to `frontend-craft-design-engineering` or `generative_ui`.
  - Video reels or AI photo synthesis -> route to `video-edit-and-generator` or `image-generate`.

## 2. Non-Negotiable Global Directive — Light Theme Always
All generated DOCX, PPTX, XLSX, PDF, HTML, and SVG artifacts **must** use a light-background theme (`#FFFFFF` or near-white `>= #F5F5F5`), dark ink (`#111827` / `#1F2937` / `#374151`, contrast `>= 4.5:1`), and accent tokens reserved strictly for headings, borders, table header tints (10–15% opacity), and callout highlights. Even if a dark archetype (`technology_futuristic`, `luxury_hospitality`) is selected or dark mode is requested, lock surfaces to light and note the directive cleanly.

## 3. Adaptive Router & Two Production Paths
Silently classify **Purpose**, **Audience**, **Format**, **Template** ([template-library.md](./references/template-library.md)), and **Archetype** ([design_intelligence.md](./references/design_intelligence.md)) before writing any file. Ask at most **one** clarifying question only when the topic is missing.

- **Path A — Unified Single-Spec (`engine_docgen.py`)**: One JSON spec generates PPTX + DOCX + PDF + XLSX using the 7 light-locked colour presets (`navy`, `teal`, `plum`, `forest`, `charcoal`, `royal`, `crimson` in [palettes.json](./references/palettes.json)).
- **Path B — Format-Specific Engines**: Direct CLI control for all 12 archetypes, academic lab records ([educational_standards.md](./references/educational_standards.md)), self-contained light-locked HTML, RTF 1.9 (stdlib-only), or SVG architecture diagrams using the full [document_spec.json](./schemas/document_spec.json) schema.

```powershell
# 1. Verify or install dependencies & probe local preview tools
python scripts/bootstrap.py
Get-Command soffice, libreoffice, pdftoppm -ErrorAction SilentlyContinue

# 2. Path A: Multi-format build from unified JSON spec
python scripts/engine_docgen.py examples/hackathon_spec.json output/

# 3. Path B: Targeted single-format engines
python scripts/engine_docx.py --spec examples/sample_lab_record.json --out output/lab.docx
python scripts/engine_pptx.py --spec examples/sample_business_deck.json --out output/deck.pptx
python scripts/engine_xlsx.py --spec examples/sample_financial_model.json --out output/model.xlsx
python scripts/engine_pdf.py  --spec examples/sample_lab_record.json --out output/lab.pdf
python scripts/engine_html.py --spec examples/design_showcase.json --out output/report.html
python scripts/engine_svg.py  --spec examples/design_showcase.json --out output/diagram.svg
python scripts/engine_rtf.py  --spec examples/design_showcase.json --out output/document.rtf

# 4. Mandatory 200-point QA gate (max 3 repair-rebuild loops)
python scripts/qa_score.py output/hackathon_proposal.pptx --min 185
```

## 4. Universal Design, Security & Academic Standards
- **Typography & Grid**: Max 2 font families, body 1.4 line-height (`45–75ch`), slides `<= 40` words with `>= 18pt` body (`>= 25%` whitespace), and `keep_with_next` / `KeepTogether` on all headings. See [typography-layout.md](./references/typography-layout.md) and [design-system.md](./references/design-system.md).
- **Security Guards**:
  - **XLSX Formula Injection**: Prefix strings starting with `=`, `+`, `-`, `@`, `\t`, or `\r` with `'` in non-formula cells.
  - **RTF / HTML Escaping**: Escape `\`, `{`, `}` in RTF strings; apply `html.escape()` / Jinja2 `autoescape=True` in HTML.
  - **Path & Privacy Hygiene**: Validate embedded image paths stay inside the working project directory, strip author/tool PDF metadata for public docs, and write atomically (`.tmp` -> rename).
- **Academic & Lab Specialist Mode**: Auto-activates on keywords (`lab record`, `experiment`, `MCA`, `BCA`, `thesis`, `viva`) using real unfabricated terminal outputs and the 10-section schema in [educational_standards.md](./references/educational_standards.md).

## 5. Production Failure Modes & Self-Healing Repair (Veteran Field Notes)
- **Font-Metric Substitution Overflow**: Authoring a deck expecting Calibri/Inter and rendering in Linux LibreOffice (`Liberation Sans` / `DejaVu`) expands line widths by 6–10%, overflowing slide text boxes. Keep `>= 12%` horizontal safety margin or embed cross-platform TTF fonts cleanly.
- **Unicode & Math Glyph Tofu Boxes in PDF**: Standard ReportLab built-in Helvetica lacks box-drawing, currency, or non-Latin glyphs (`₹`, `→`, `✓`, CJK), silently rendering `■` squares. Register a Unicode TTF font (`DejaVuSans` / `NotoSans`) before building PDFs with symbols.
- **Orphaned Headings & Trailing Ghost Pages**: A trailing `Spacer` or `PageBreak` at the end of a section creates an empty final page; wrap heading+first-paragraph blocks in `KeepTogether` and trim trailing breaks (`DEF-001`..`DEF-008` in [quality_rubric.md](./references/quality_rubric.md)).
- **False Pass on `qa_score.py` Alone**: Structural scoring checks counts, bounds, and metadata—it cannot judge visual overlap or factual truth. Render PDFs/PPTX/DOCX pages via `soffice --headless --convert-to pdf` + `pdftoppm -png` and inspect first, middle, and final pages via `read_file`.

## 6. Completion Gate
Deliver only when outputs are non-zero bytes, `qa_score.py` scores `>= 185/200` (Master+ tier in [mastery-200.md](./references/mastery-200.md)), rendered visual inspection shows zero overflow/clipping/blank pages, and zero `[TODO]` or fabricated metrics remain. Organize final deliverables under `output/<slug>/{source,assets,final,quality-report}/`.

## 7. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Before building a multi-deliverable pack, ask one clarifying question at a time (with a default): target format bundle (PPTX+PDF vs DOCX+XLSX), audience tone (boardroom vs academic/examiner), and whether raw source numbers/brief are final.
- **`/learn`**: Capture recurring font-wrapping widths, custom university cover specs, and defect auto-repairs into `learning_proposal.md`.
- **`/boost`**: Escalate when orchestrating complex multi-sheet dynamic XLSX financial models (`INDIRECT`/`INDEX-MATCH`/charts), custom SVG architecture topologies, or multi-iteration `qa_score.py` defect triage.
- **`/automatic-choose-skills`**: Chain `academic-report-writer` or `technical-researcher` for cited research synthesis before rendering, `image-generate` for bespoke diagrams/hero visuals embedded into `assets/`, `writing-humanizer-prose-polish` to de-slop executive narratives, and `data-engineering-pipelines` for upstream telemetry CSV/Parquet aggregations.

## 8. References & Examples Index
- **Architecture & Palettes**: [format_matrix.md](./references/format_matrix.md) | [design_intelligence.md](./references/design_intelligence.md) | [palettes.json](./references/palettes.json) | [design-system.md](./references/design-system.md) | [typography-layout.md](./references/typography-layout.md)
- **Templates, QA & Academic Specs**: [template-library.md](./references/template-library.md) | [mastery-200.md](./references/mastery-200.md) | [quality_rubric.md](./references/quality_rubric.md) | [educational_standards.md](./references/educational_standards.md) | [document_spec.json](./schemas/document_spec.json)
- **Runnable Examples & Briefs**: [sample_brief.md](./examples/sample_brief.md) | [sample_business_deck.json](./examples/sample_business_deck.json) | [hackathon_spec.json](./examples/hackathon_spec.json) | [design_showcase.json](./examples/design_showcase.json) | [sample_financial_model.json](./examples/sample_financial_model.json) | [sample_lab_record.json](./examples/sample_lab_record.json)
