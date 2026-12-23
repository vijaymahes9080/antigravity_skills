---
name: workflow-automation-scripting
description: Automated repetitive workflows, batch document processing, Excel/CSV spreadsheet manipulation, headless API pipelines, and cross-platform scripting in Node.js and Python.
---

# Master Workflow Automation & Scripting

## 1. Intended Role & Domain
- **Primary Domain**: Automation & Process Engineering
- **Target Roles**: Workflow Automation Engineer, Business Process Automation Specialist, Data Munging Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"automate workflow"`, `"batch process files"`, `"spreadsheet automation"`, `"excel csv automation"`, `"data munging script"`, `"automate repetitive tasks"`, `"etl script"`.
- **Contextual Inferences**: High-frequency repetitive manual tasks, multi-file directory parsing, CSV/Excel/JSON transformations.
- **Chained Predecessors**: `task-decomposition`.
- **Explicit Exclusions**:
  - Interactive multi-page frontend web applications.
  - Low-level embedded hardware firmware.

## 3. Real-Time Execution & Research Workflow
1. **Non-Destructive Source Inspection**:
   ```bash
   head -n 5 data/*.csv 2>/dev/null || echo "Check data directory"
   ```
   - Never overwrite raw input files; write to a separate output directory.
2. **Schema & Encoding Normalization**:
   - Handle UTF-8/UTF-16/Latin-1 encodings (`errors='replace'`), strip whitespace, and normalize column headers.
3. **Chunked, Idempotent Processing**:
   - Stream large files in chunks so memory stays bounded. Ensure re-running the script produces identical output without duplicates.
4. **Dry-Run & Atomic Writes**:
   - Provide `--input`, `--output`, `--dry-run`, and `--verbose` CLI flags. Write to a `.tmp` file and atomically `.replace()` the target.

```python
import csv
from pathlib import Path

def process_records(input_path: Path, output_path: Path, dry_run: bool = False) -> int:
    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with open(input_path, mode="r", encoding="utf-8", errors="replace") as infile:
        reader = csv.DictReader(infile)
        fieldnames = [c.strip().lower().replace(" ", "_") for c in (reader.fieldnames or [])]
        rows = [
            {k.strip().lower().replace(" ", "_"): v.strip() for k, v in row.items()}
            for row in reader
        ]

    if dry_run:
        print(f"[DRY-RUN] Would write {len(rows)} rows to {output_path}")
        return len(rows)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    tmp = output_path.with_suffix(".tmp")
    with open(tmp, mode="w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(output_path)
    return len(rows)
```

## 4. Efficiency, Effectiveness & Creativity
- **Error Ledger**: Route malformed rows to `errors.log` with row numbers instead of crashing a 100,000-row batch job on row 99,412.
- **Checkpoint/Resume Cursor**: Persist the last processed file/row offset to a `.checkpoint` file so interrupted batch jobs resume cleanly without reprocessing.

## 5. Verification Gates & Quality Standards
- **Idempotency & Dry-Run Gate**: Run with `--dry-run` first, then execute twice and verify `sha256` of output is identical and row counts match expectations.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Modifying input files in-place without backup or atomic `.tmp` swap.
- **Edge Case**: Windows vs. POSIX line endings (`\r\n` vs `\n`)—always open CSVs with `newline=""` in Python `csv` module.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Dry-Run & Idempotency First**: Every batch script must support safe preview (`--dry-run`), skip already-processed items cleanly, and write atomically (temp file → rename) to prevent corrupted partial outputs.
- **Cross-Platform Hygiene**: Handle Windows PowerShell paths, UTF-8 encoding, spaces in filenames, and explicit exit codes cleanly—zero brittle shell-quoting assumptions.
- **Structured Logging**: Emit clear counts (`processed / skipped / failed`) and actionable error messages so unattended runs diagnose themselves.
