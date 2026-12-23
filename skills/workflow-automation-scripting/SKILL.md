---
name: workflow-automation-scripting
description: >-
  Build resilient batch processing pipelines, Excel/CSV/JSONL data-munging scripts,
  headless API/webhook automations, and cross-platform CLI utilities in Python 3.12+ and
  Node.js 22+. Enforces dry-run previews, atomic staging writes, checkpoint-resume ledgers,
  encoding/timezone safety, and strict idempotency. Do not use for interactive frontend UIs
  or embedded microcontroller firmware.
---

# Workflow Automation & Batch Scripting

## 1. Mental Model: Two-Phase Disk Commit & Checkpoint-Resume

Unattended automation scripts fail at row 99,412 of 100,000, not row 1. Design every batch script around a **Two-Phase Commit + Cursor Ledger**:

$$\text{Raw Input (Read-Only)} \xrightarrow{\text{Stream + Validate}} \text{Staging (.tmp)} \xrightarrow{\text{Atomic Rename}} \text{Target Output} + \text{Dead-Letter Ledger} + \text{.checkpoint}$$

Never mutate source directories in place, never hold 500k spreadsheet rows in RAM, and never fail an entire nightly run because 3 rows had malformed UTF-8 bytes or missing dates.

See [CSV, Excel, Encoding & Streaming Playbook](references/csv-excel-encoding-and-streaming.md) for BOM traps, leading-zero preservation, `openpyxl` streaming, and formula-injection sanitization.

---

## 2. Production Failure Modes (30-Year Batch & ETL Craft)

1. **The Silent UTF-8 BOM & Leading-Zero Erasure**: Excel exports prepend a 3-byte BOM (`\xef\xbb\xbf`). Opening with plain `encoding="utf-8"` turns the first column header into `"\ufeffid"`, causing silent `KeyError: 'id'` crashes—always read CSVs with `encoding="utf-8-sig"`. Worse, letting `pandas.read_csv()` auto-infer types turns postal code `"02139"` or SKU `"00481"` into integer `2139` / `481`—force `dtype=str` at ingestion.
2. **Naive Timestamp & DST Shift Corruption**: Scheduling cron scripts in local wall-clock time or parsing `"2026-03-08 02:30"` without IANA zoneinfo silently duplicates or drops 1 hour of records twice a year. Parse timestamps into timezone-aware UTC (`datetime.now(UTC)`) internally and convert to local display zones only at presentation boundaries.
3. **Windows CRLF Double-Spacing & PowerShell Quoting Traps**: Using Python `csv.writer` without `newline=""` on Windows inserts `\r\r\n`, producing blank alternating rows in Excel. Meanwhile, passing spaces or `&` inside Windows `cmd`/`PowerShell` without `subprocess.run([exe, arg], shell=False)` breaks paths containing `C:\Users\First Last\`.
4. **Non-Idempotent API / Webhook Replay**: A batch script iterating 2,000 invoices crashes on item #1,400; re-running from scratch double-bills the first 1,399 customers. Persist a **content-addressed idempotency key** (`sha256(row_id + payload_hash)`) in SQLite or `.checkpoint.jsonl` and pass `Idempotency-Key` headers on mutating HTTP calls.
5. **Memory Explosion on `.xlsx` Files**: Standard `openpyxl.load_workbook("huge.xlsx")` materializes XML DOM trees in memory, consuming ~4–6 GB RAM for a 150 MB workbook. Always pass `read_only=True, data_only=True` for reads and `write_only=True` for exports.

---

## 3. Production Script Architecture (Python 3.12+ & Node 22+)

Every automation script MUST ship with `--input`, `--output`, `--dry-run`, `--resume`, and `--dead-letter` CLI flags, emit structured counts (`processed / skipped / failed`), and execute atomic `.tmp -> replace()` writes:

```python
from __future__ import annotations
import argparse, csv, hashlib, json, sys
from pathlib import Path

def normalize_header(col: str) -> str:
    return col.strip().lower().replace(" ", "_")

def row_digest(row: dict[str, str]) -> str:
    canonical = json.dumps(row, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()[:16]

def run_pipeline(src: Path, dst: Path, err_log: Path, ckpt: Path, dry_run: bool) -> int:
    seen = set(ckpt.read_text(encoding="utf-8").splitlines()) if ckpt.exists() else set()
    processed = skipped = failed = 0
    dst.parent.mkdir(parents=True, exist_ok=True)
    tmp_dst = dst.with_suffix(dst.suffix + ".tmp")

    with (
        src.open("r", encoding="utf-8-sig", errors="replace", newline="") as fin,
        tmp_dst.open("w", encoding="utf-8", newline="") as fout,
        err_log.open("a", encoding="utf-8") as ferr,
        ckpt.open("a", encoding="utf-8") as fckpt,
    ):
        reader = csv.DictReader(fin)
        if not reader.fieldnames:
            raise ValueError(f"Empty or headerless CSV: {src}")
        fields = [normalize_header(c) for c in reader.fieldnames]
        writer = csv.DictWriter(fout, fieldnames=fields)
        writer.writeheader()

        for idx, raw in enumerate(reader, start=2):
            clean = {normalize_header(k): (v or "").strip() for k, v in raw.items() if k}
            digest = row_digest(clean)
            if digest in seen:
                skipped += 1
                continue
            if not clean.get(fields[0]):
                ferr.write(json.dumps({"line": idx, "reason": "missing_primary_key", "row": clean}) + "\n")
                failed += 1
                continue
            if not dry_run:
                writer.writerow(clean)
                fckpt.write(digest + "\n")
                seen.add(digest)
            processed += 1

    if dry_run:
        tmp_dst.unlink(missing_ok=True)
    else:
        tmp_dst.replace(dst)

    print(json.dumps({"processed": processed, "skipped": skipped, "failed": failed, "dry_run": dry_run}))
    return 1 if failed > 0 and processed == 0 else 0
```

---

## 4. Verification Gates

1. **Dry-Run Diff Gate**: Execute `--dry-run` on a real sample slice and confirm zero writes to the destination directory (`git status` or timestamp unchanged).
2. **Idempotency Replay Gate**: Run the script twice consecutively against the same input; verify the second run skips 100% of previously checkpointed rows (`skipped == N, processed == 0`) or produces byte-identical output SHA-256.
3. **Hostile Input Smoke Test**: Include at least one row with a UTF-8 BOM, leading-zero ID (`"00742"`), embedded comma/newline inside quotes, and non-ASCII Unicode (`"München / 東京"`) in your test fixture.

---

## 5. Interactive Workflow Integration

- **`/grill-me` (Pre-Script Interrogation)**: Before writing an automation script, ask one question at a time with defaults: *"Should malformed rows abort the whole batch or route to a JSONL dead-letter file for later replay (default: route to `errors.jsonl` and keep valid rows moving)?"*, *"How do we define record uniqueness for idempotent re-runs—a natural ID column or a full-row SHA-256?"*, and *"Are downstream spreadsheets opened in Excel (requiring formula-injection prefix escaping and UTF-8 BOM) or ingested by POSIX tools (UTF-8 without BOM)?"*
- **`/boost` (Deep Pipeline Escalation)**: Escalate to `/boost` when orchestrating multi-API rate-limited ETL pipelines with token-bucket throttling, reconciling fuzzy cross-sheet joins across 100k+ records, or converting brittle macro workbooks into deterministic Python/Polars pipelines.
- **`/learn` (Incident-to-Utility Capture)**: Whenever a batch run uncovers a new vendor export quirk (e.g., Windows-1252 smart quotes, shifted date serials in `.xls`, or pagination cursor drift), codify that parser normalizer via `/learn` into a reusable project helper.
- **`/automatic-choose-skills` (Cross-Domain Handoffs)**: Route heavy analytical/DuckDB/Iceberg pipelines to `data-engineering-pipelines`, automated `pytest` regression suites for script transforms to `testing-unit-test-generation`, Playwright-driven headless portal scraping to `playwright-cli`, and modern Python packaging (`uv`, PEP 695) to `python-pro`.
