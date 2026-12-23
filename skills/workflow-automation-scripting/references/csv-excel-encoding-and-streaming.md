# CSV, Excel, Encoding & Streaming Playbook

## 1. Encoding & Locale Landmines

| Trap | Symptom | Deterministic Fix |
| :--- | :--- | :--- |
| **UTF-8 BOM (`\xef\xbb\xbf`)** | `KeyError` on first column name when reading Excel CSV exports | Read with `encoding="utf-8-sig"`; write UTF-8 (no BOM) for APIs/POSIX or `utf-8-sig` only when Excel double-click compatibility is requested. |
| **Windows-1252 / Latin-1 Mojibake** | `Ã©` or `UnicodeDecodeError` on smart quotes (`“ ” —`) | Probe BOM/charset (`charset_normalizer`), or fallback gracefully with explicit `errors="replace"` + warning count in ledger. |
| **Excel Formula Injection (CWE-1236)** | User-supplied cell starting with `=`, `+`, `-`, `@`, `\t`, `\r` executes commands when opened in Excel | Prefix untrusted cells matching `^[=+\-@\t\r]` with a single quote `'` before writing CSV/XLSX reports. |
| **1900 Leap-Year Date Serial Bug** | Excel treats 1900 as a leap year; integer serial `46000` appears instead of `YYYY-MM-DD` | Always read `.xlsx` via `openpyxl` (`cell.value` yields `datetime`) and serialize strictly as ISO-8601 UTC (`YYYY-MM-DDTHH:MM:SSZ`). |

## 2. Streaming `.xlsx` Workbooks Without OOM

```python
import openpyxl

def stream_xlsx_rows(path: str, sheet_name: str | None = None):
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    try:
        ws = wb[sheet_name] if sheet_name else wb.active
        rows = ws.iter_rows(values_only=True)
        headers = [str(h or "").strip() for h in next(rows)]
        for r in rows:
            yield dict(zip(headers, r))
    finally:
        wb.close()  # read_only=True holds an open zip handle until explicitly closed
```

**Critical Detail**: Always call `wb.close()` in `finally:` when `read_only=True`—on Windows, an unclosed `openpyxl` zip handle locks the `.xlsx` file against subsequent moves or atomic renames (`PermissionError: [WinError 32]`).

## 3. Node.js 22+ Cross-Platform Scripting Hygiene

- Use `node:fs/promises` (`rename`, `mkdir(..., { recursive: true })`), `node:path` (`path.join`, never string concatenation with `/` or `\`), and `node:readline/promises` for line-by-line JSONL/CSV streaming.
- Parse CLI flags natively without external bloat using `import { parseArgs } from 'node:util'`.
- On Windows, pass `windowsHide: true` and array args to `execFile` / `spawn` (never `shell: true` with interpolated filenames).
