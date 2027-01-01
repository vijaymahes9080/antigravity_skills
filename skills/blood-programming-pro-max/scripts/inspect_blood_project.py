#!/usr/bin/env python3
"""Zero-dependency Blood toolchain & project inspector for blood-programming-pro-max.

Checks:
- Local `blood`, `clang`, `llc`, `lld-link`, and `wsl` availability
- Default Windows install path (%LOCALAPPDATA%\\Programs\\Blood\\bin)
- `.blood` source files and common pre-alpha risk signals (crypto/TLS keywords,
  unpinned versions, synthetic-data reminder)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", "build", "dist", "target", "node_modules", ".idea", ".vscode"}


def run_ver(cmd: list[str]) -> str | None:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=5, check=False)
        out = (proc.stdout or proc.stderr).strip().splitlines()
        return out[0] if proc.returncode == 0 and out else None
    except (OSError, subprocess.SubprocessError):
        return None


def inspect_toolchain() -> dict[str, Any]:
    win_default = None
    local_app_data = os.environ.get("LOCALAPPDATA")
    if local_app_data:
        candidate = Path(local_app_data) / "Programs" / "Blood" / "bin" / "blood.exe"
        if candidate.is_file():
            win_default = str(candidate)
    return {
        "blood": run_ver(["blood", "--version"]),
        "blood_windows_default_path": win_default,
        "clang": run_ver(["clang", "--version"]),
        "llc": run_ver(["llc", "--version"]),
        "lld_link": run_ver(["lld-link", "--version"]),
        "wsl_available": run_ver(["wsl", "--status"]) is not None,
    }


def inspect_project(root: Path) -> dict[str, Any]:
    blood_files = [
        p for p in root.rglob("*.blood")
        if p.is_file() and not any(part in SKIP_DIRS for part in p.relative_to(root).parts)
    ]
    findings: list[dict[str, str]] = []
    has_pin = any((root / name).is_file() for name in ("blood.toml", "blood-version", ".blood-version", "Blood.toml"))

    if blood_files and not has_pin:
        findings.append({
            "file": "<project>",
            "finding": "No obvious Blood compiler pin file detected — document exact `blood --version` for reproducibility",
        })

    for bf in blood_files:
        rel = str(bf.relative_to(root))
        try:
            text = bf.read_text(encoding="utf-8", errors="ignore")[:262_144]
        except OSError:
            continue
        if re.search(r"\b(tls|ssl|aes|rsa|chacha|ecdsa|hmac|bcrypt|argon2)\b", text, flags=re.IGNORECASE):
            findings.append({
                "file": rel,
                "finding": "Crypto/TLS keyword detected — do NOT use unaudited pre-alpha Blood cryptography/TLS in production",
            })
        if "view_escapes" in text or "unsafe" in text:
            findings.append({
                "file": rel,
                "finding": "Manual review recommended for ownership/view/unsafe invariants on exact compiler version",
            })

    return {
        "blood_file_count": len(blood_files),
        "sample_files": [str(p.relative_to(root)) for p in blood_files[:10]],
        "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect Blood toolchain and project readiness.")
    parser.add_argument("path", nargs="?", default=".", help="Path to Blood project directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.exists():
        print(f"Error: path does not exist: {root}", file=sys.stderr)
        return 2

    tc = inspect_toolchain()
    proj = inspect_project(root)
    report = {"root": str(root), "toolchain": tc, "project": proj}

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"Project: {report['root']}")
    print(f"Blood CLI: {tc['blood'] or 'not installed'}")
    if tc["blood_windows_default_path"]:
        print(f"Blood default Windows binary: {tc['blood_windows_default_path']}")
    print(f"LLVM/Toolchain: clang={tc['clang'] or 'missing'}, llc={tc['llc'] or 'missing'}, lld-link={tc['lld_link'] or 'missing'}, wsl={tc['wsl_available']}")
    print(f".blood files: {proj['blood_file_count']}")
    if proj["findings"]:
        print(f"\nFindings ({len(proj['findings'])}):")
        for item in proj["findings"]:
            print(f"  - [{item['file']}] {item['finding']}")
    else:
        print("\nFindings: none detected by static scan")
    if not tc["blood"]:
        print("\nNote: Local Blood compiler not detected. Do not fabricate verified syntax, builds, or benchmarks.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
