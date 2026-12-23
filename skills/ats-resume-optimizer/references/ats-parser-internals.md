# ATS Parser Internals & PDF Extraction Diagnostics

Use this reference to prevent silent parsing corruption across Workday, Greenhouse, Lever, Ashby, iCIMS, and LLM-augmented recruiting pipelines (e.g., Workday Illuminate).

---

## 1. How ATS Parsers Reconstruct Your PDF

1. **Byte-Stream Extraction**: Tools such as Apache PDFBox, `pdfminer`, or cloud OCR/text-layer extractors read glyph drawing instructions `(text, x, y)` without interpreting CSS/visual boxes.
2. **Baseline Clustering**: Fragments whose vertical coordinates satisfy $|y_1 - y_2| \le 3.5\text{ pt}$ are grouped into a single logical line and sorted left-to-right ($x_1 < x_2$).
3. **NER & Semantic Mapping**: Named Entity Recognition segments `WORK_EXPERIENCE`, `TITLE`, `COMPANY`, `DATE_RANGE`, `SKILL`, and `EDUCATION`. Any column interleaving scrambles line boundaries and breaks `COMPANY` / `DATE_RANGE` pairing.

### Platform Quirks (2025–2026 Field Notes)
| Platform | Parsing Sensitivity | Concrete Rule |
| :--- | :--- | :--- |
| **Workday** | Strict profile auto-fill; sensitive to date formats (`MMM YYYY – MMM YYYY` or `MM/YYYY`) and column interleaving | Single-column only; put `Title | Company | Location | MMM YYYY – Present` on clean consecutive lines |
| **Greenhouse** | Enforces **2.5 MB** file size ceiling; breaks on complex multi-column tables and graphic badges | Keep PDF < 1 MB (standard fonts, no embedded raster headshots); avoid `<table>` layouts |
| **Ashby** | Modern layout/LLM parser; handles cleaner formatting better but still scrambles nested text boxes and floating callouts | Maintain monotonic vertical flow ($y_{k+1} < y_k$ in PDF coordinates) |
| **Lever** | Prefers crisp standard section titles (`Experience`, `Skills`, `Education`) and plain bullet markers (`•` or `-`) | Avoid custom icon fonts (FontAwesome glyphs extract as `?` or private-use Unicode garbage) |

---

## 2. Self-Test Your Exported PDF Locally

Before uploading a final PDF, extract its raw text stream to see **exactly** what the ATS ingests:

```powershell
# Option A: Poppler pdftotext (checks raw reading order)
pdftotext resume.pdf - | Select-Object -First 60

# Option B: Python pypdf / pdfplumber quick reading-order check
python -c "import pypdf; r=pypdf.PdfReader('resume.pdf'); print('\n---PAGE---\n'.join(p.extract_text() or '' for p in r.pages))"
```

### Pass/Fail Inspection Criteria
- **PASS**: Name, email, LinkedIn/GitHub URL appear at the very top; each job header stays intact on its own lines; bullets follow their exact parent job in chronological order; zero garbled ligatures (`ﬁ` -> `?`) or PUA glyph boxes.
- **FAIL**: Sidebar skills appear mid-sentence inside Experience bullets; contact details vanish (trapped in Word/Google Docs header); bullet text appears out of chronological order; hidden white-font text block appears in plain output.

---

## 3. Structural Sanitization Rules
- Use **standard sans-serif or serif system/embedded fonts** (Inter, Calibri, Arial, Georgia, Computer Modern with proper ToUnicode CMap).
- Place contact line directly in the **main document body** at the top—never inside the Word/Docs header margin.
- Use `PDF` exported directly from Google Docs, Microsoft Word, LaTeX, or Typst (`typst compile`)—never "Print to Image PDF" or Canva flattened vector exports.
