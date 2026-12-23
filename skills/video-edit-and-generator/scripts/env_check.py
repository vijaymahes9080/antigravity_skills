#!/usr/bin/env python3
"""Environment and hardware capability inspector for video-edit-and-generator."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import platform
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

_SCRIPT_DIR = str(Path(__file__).resolve().parent)
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from ffmpeg_resolver import resolve_binary


def _run_version(cmd: list[str]) -> str | None:
    """Run a version command and return the first non-empty line, or None."""
    try:
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=5,
            check=False,
        )
        output = (proc.stdout or proc.stderr or "").strip()
        return output.splitlines()[0] if output else None
    except (OSError, subprocess.SubprocessError):
        return None


def _check_cli(name: str, version_args: list[str], required: bool = False) -> dict[str, Any]:
    """Check whether a CLI binary is installed on PATH or known package paths."""
    path = resolve_binary(name) if name in {"ffmpeg", "ffprobe"} else shutil.which(name)
    if not path:
        return {
            "name": name,
            "status": "MISSING_REQUIRED" if required else "OPTIONAL_MISSING",
            "path": None,
            "version": None,
        }
    ver = _run_version([path, *version_args])
    return {
        "name": name,
        "status": "INSTALLED_VERIFIED",
        "path": path,
        "version": ver or "detected",
    }


def _check_python_pkg(pkg: str, import_name: str | None = None) -> dict[str, Any]:
    """Check if a Python package is importable."""
    mod = import_name or pkg
    spec = importlib.util.find_spec(mod)
    return {
        "name": pkg,
        "status": "INSTALLED_VERIFIED" if spec is not None else "OPTIONAL_MISSING",
    }


def _check_comfyui(url: str = "http://127.0.0.1:8188/system_stats") -> dict[str, Any]:
    """Probe local ComfyUI server reachability without modifying state."""
    try:
        with urllib.request.urlopen(url, timeout=1.5) as resp:
            if resp.status == 200:
                return {"name": "comfyui", "status": "INSTALLED_VERIFIED", "endpoint": url}
    except (urllib.error.URLError, TimeoutError, OSError):
        pass
    return {
        "name": "comfyui",
        "status": "HARDWARE_DEPENDENT",
        "endpoint": url,
        "note": "Not running on 127.0.0.1:8188; requires local ComfyUI + >=8GB VRAM GPU.",
    }


def _detect_gpu() -> dict[str, Any]:
    """Detect GPU vendor and approximate VRAM."""
    nvidia = shutil.which("nvidia-smi")
    if nvidia:
        out = _run_version(
            [nvidia, "--query-gpu=name,memory.total", "--format=csv,noheader"]
        )
        if out:
            return {"vendor": "NVIDIA", "details": out, "cuda_capable": True}

    if platform.system() == "Windows":
        try:
            proc = subprocess.run(
                [
                    "powershell",
                    "-NoProfile",
                    "-Command",
                    "Get-CimInstance Win32_VideoController | Select-Object -ExpandProperty Name",
                ],
                capture_output=True,
                text=True,
                timeout=6,
                check=False,
            )
            names = [line.strip() for line in (proc.stdout or "").splitlines() if line.strip()]
            if names:
                return {
                    "vendor": "Detected",
                    "details": "; ".join(names),
                    "cuda_capable": any("NVIDIA" in n.upper() for n in names),
                }
        except (OSError, subprocess.SubprocessError):
            pass

    return {"vendor": "Unknown/CPU-only", "details": "No CUDA GPU detected", "cuda_capable": False}


def inspect_environment() -> dict[str, Any]:
    """Collect full environment capability report."""
    cli_tools = [
        _check_cli("python", ["--version"], required=True),
        _check_cli("node", ["--version"], required=False),
        _check_cli("npm", ["--version"], required=False),
        _check_cli("ffmpeg", ["-version"], required=True),
        _check_cli("ffprobe", ["-version"], required=True),
        _check_cli("blender", ["--version"], required=False),
        _check_cli("git", ["--version"], required=False),
    ]

    python_packages = [
        _check_python_pkg("numpy"),
        _check_python_pkg("pillow", "PIL"),
        _check_python_pkg("moviepy"),
        _check_python_pkg("opentimelineio"),
        _check_python_pkg("faster-whisper", "faster_whisper"),
        _check_python_pkg("edge-tts", "edge_tts"),
        _check_python_pkg("kokoro"),
    ]

    api_keys = {
        "OPENAI_API_KEY": "CONFIGURED" if os.environ.get("OPENAI_API_KEY") else "API_REQUIRED_UNSET",
        "ELEVENLABS_API_KEY": "CONFIGURED" if os.environ.get("ELEVENLABS_API_KEY") else "API_REQUIRED_UNSET",
        "REPLICATE_API_TOKEN": "CONFIGURED" if os.environ.get("REPLICATE_API_TOKEN") else "API_REQUIRED_UNSET",
    }

    return {
        "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "gpu": _detect_gpu(),
        "cli_tools": cli_tools,
        "python_packages": python_packages,
        "comfyui": _check_comfyui(),
        "api_adapters": api_keys,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect video production environment.")
    parser.add_argument("--json", action="store_true", help="Output JSON report.")
    args = parser.parse_args()

    report = inspect_environment()
    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print("=== Video Edit & Generator: Environment Report ===")
    print(f"OS  : {report['os']}")
    print(f"GPU : {report['gpu']['details']} (CUDA: {report['gpu']['cuda_capable']})")
    print("\n[CLI Tools]")
    for item in report["cli_tools"]:
        print(f"  - {item['name']:10s}: {item['status']:20s} ({item['version'] or 'not found'})")
    print("\n[Python Packages]")
    for pkg in report["python_packages"]:
        print(f"  - {pkg['name']:16s}: {pkg['status']}")
    print(f"\n[ComfyUI]\n  - {report['comfyui']['status']} ({report['comfyui'].get('note', report['comfyui']['endpoint'])})")
    print("\n[Optional Cloud API Keys]")
    for k, v in report["api_adapters"].items():
        print(f"  - {k:20s}: {v}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
