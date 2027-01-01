#!/usr/bin/env python3
"""Zero-dependency Rust/Cargo project inspector for rust-programming-pro-max.

Inspects a target directory to report:
- Local Rust toolchain (`rustc`, `cargo`, `rustup`)
- Cargo.toml edition, MSRV (`rust-version`), workspace structure, release profile
- Key ecosystem crates (tokio, axum, clap, serde, embassy-*, sqlx, rayon, etc.)
- `no_std`, `unsafe` blocks, `extern "C"`, and common risk signals
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

SKIP_DIRS = {".git", "target", "node_modules", ".idea", ".vscode"}
KNOWN_CRATES = (
    "tokio", "axum", "actix-web", "clap", "serde", "sqlx", "rayon",
    "thiserror", "anyhow", "tracing", "embassy-executor", "embassy-time",
    "embassy-sync", "embassy-rp", "embassy-stm32", "embassy-nrf",
    "wasm-bindgen", "candle-core", "ort", "criterion", "proptest",
)


def cmd_version(cmd: list[str]) -> str | None:
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=5, check=False)
        if proc.returncode != 0:
            return None
        lines = (proc.stdout or proc.stderr).strip().splitlines()
        return lines[0] if lines else None
    except (OSError, subprocess.SubprocessError):
        return None


def iter_rs_files(root: Path):
    for path in root.rglob("*.rs"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        yield path


def read_safe(path: Path, max_bytes: int = 262_144) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")[:max_bytes]
    except OSError:
        return ""


def inspect_cargo(root: Path) -> dict[str, Any]:
    info: dict[str, Any] = {
        "has_cargo_toml": (root / "Cargo.toml").is_file(),
        "has_cargo_lock": (root / "Cargo.lock").is_file(),
        "has_toolchain_file": (root / "rust-toolchain.toml").is_file() or (root / "rust-toolchain").is_file(),
        "has_cargo_config": (root / ".cargo/config.toml").is_file() or (root / ".cargo/config").is_file(),
        "is_workspace": False,
        "editions": [],
        "msrvs": [],
        "detected_crates": [],
        "release_profile_configured": False,
        "rs_file_count": 0,
        "no_std": False,
        "unsafe_block_count": 0,
        "ffi_extern_count": 0,
    }

    cargo_toml = root / "Cargo.toml"
    if cargo_toml.is_file():
        text = read_safe(cargo_toml)
        info["is_workspace"] = "[workspace]" in text
        info["release_profile_configured"] = "[profile.release]" in text
        info["editions"] = sorted(set(re.findall(r'^\s*edition\s*=\s*"([^"]+)"', text, flags=re.MULTILINE)))
        info["msrvs"] = sorted(set(re.findall(r'^\s*rust-version\s*=\s*"([^"]+)"', text, flags=re.MULTILINE)))
        for crate in KNOWN_CRATES:
            if re.search(rf'^\s*{re.escape(crate)}\s*=', text, flags=re.MULTILINE):
                info["detected_crates"].append(crate)

    findings: list[dict[str, str]] = []
    if info["has_cargo_toml"] and not info["release_profile_configured"]:
        findings.append({"file": "Cargo.toml", "finding": "No [profile.release] tuning (consider lto/codegen-units/strip based on benchmark)"})

    for rs in iter_rs_files(root):
        info["rs_file_count"] += 1
        rel = str(rs.relative_to(root))
        text = read_safe(rs)
        if "#![no_std]" in text:
            info["no_std"] = True
        unsafe_hits = len(re.findall(r"\bunsafe\s*\{|\bunsafe\s+fn\b|\bunsafe\s+impl\b", text))
        if unsafe_hits:
            info["unsafe_block_count"] += unsafe_hits
            if "// SAFETY:" not in text and "# Safety" not in text:
                findings.append({"file": rel, "finding": f"{unsafe_hits} unsafe construct(s) without visible // SAFETY: or # Safety doc"})
        ffi_hits = len(re.findall(r'\bextern\s+"C"', text))
        if ffi_hits:
            info["ffi_extern_count"] += ffi_hits
        if re.search(r"#!?\s*\[\s*allow\s*\(\s*warnings\s*\)\s*\]|#!?\[\s*allow\s*\(\s*clippy::all\s*\)\s*\]", text):
            findings.append({"file": rel, "finding": "Broad warning/clippy suppression detected — prefer fixing root cause or scoped #[expect(...)]"})
        if re.search(r"\bstatic\s+mut\b", text):
            findings.append({"file": rel, "finding": "static mut detected — prefer Atomic*, OnceLock, or critical-section Mutex"})
        if "tokio::sync::mpsc::unbounded_channel" in text:
            findings.append({"file": rel, "finding": "Unbounded tokio channel — verify backpressure/OOM risk under burst load"})
        if re.search(r"\bCommand::new\(\s*\"sh\"\s*\)|Command::new\(\s*\"cmd\"\s*\)", text):
            findings.append({"file": rel, "finding": "Shell invocation via Command::new — verify zero user-input interpolation"})

    info["findings"] = findings
    return info


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect a Rust/Cargo project for toolchain, deps, and risk signals.")
    parser.add_argument("path", nargs="?", default=".", help="Path to Rust project directory")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    root = Path(args.path).resolve()
    if not root.exists():
        print(f"Error: path does not exist: {root}", file=sys.stderr)
        return 2

    info = inspect_cargo(root)
    report = {
        "root": str(root),
        "toolchain": {
            "rustc": cmd_version(["rustc", "--version"]),
            "cargo": cmd_version(["cargo", "--version"]),
            "rustup": cmd_version(["rustup", "--version"]),
        },
        "project": info,
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"Project: {report['root']}")
    tc = report["toolchain"]
    print(f"Toolchain: rustc={tc['rustc'] or 'not installed'}, cargo={tc['cargo'] or 'not installed'}")
    print(f"Cargo.toml={info['has_cargo_toml']}, workspace={info['is_workspace']}, no_std={info['no_std']}, .rs files={info['rs_file_count']}")
    if info["editions"]:
        print(f"Editions: {', '.join(info['editions'])}")
    if info["msrvs"]:
        print(f"MSRV (rust-version): {', '.join(info['msrvs'])}")
    if info["detected_crates"]:
        print(f"Detected crates: {', '.join(info['detected_crates'])}")
    print(f"unsafe constructs: {info['unsafe_block_count']}, extern \"C\" hits: {info['ffi_extern_count']}")
    findings = info["findings"]
    if findings:
        print(f"\nFindings ({len(findings)}):")
        for item in findings:
            print(f"  - [{item['file']}] {item['finding']}")
    else:
        print("\nFindings: none detected by static scan")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
