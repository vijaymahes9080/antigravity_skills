#!/usr/bin/env python3
"""Shared binary resolver for FFmpeg/FFprobe across PATH and package-manager installs."""

from __future__ import annotations

import glob
import os
import shutil
from pathlib import Path


def _first_existing(candidates: list[str]) -> str | None:
    for candidate in candidates:
        if candidate and os.path.isfile(candidate):
            return candidate
    return None


def resolve_binary(name: str) -> str | None:
    """Resolve an executable from PATH or common Windows/POSIX install locations."""
    found = shutil.which(name)
    if found:
        return found

    env_key = f"{name.upper()}_PATH"
    env_val = os.environ.get(env_key)
    if env_val and os.path.isfile(env_val):
        return env_val

    if os.name == "nt":
        exe = name if name.lower().endswith(".exe") else f"{name}.exe"
        local_app = os.environ.get("LOCALAPPDATA", "")
        user_profile = os.environ.get("USERPROFILE", "")
        prog_data = os.environ.get("ProgramData", r"C:\ProgramData")
        prog_files = os.environ.get("ProgramFiles", r"C:\Program Files")
        prog_files_x86 = os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)")

        candidates: list[str] = []
        if local_app:
            candidates.append(str(Path(local_app) / "Microsoft" / "WinGet" / "Links" / exe))
            winget_pkgs = Path(local_app) / "Microsoft" / "WinGet" / "Packages"
            if winget_pkgs.is_dir():
                gyan_matches = sorted(
                    glob.glob(str(winget_pkgs / "Gyan.FFmpeg*" / "**" / "bin" / exe), recursive=True),
                    reverse=True,
                )
                candidates.extend(gyan_matches)
                any_matches = sorted(
                    glob.glob(str(winget_pkgs / "*" / "**" / "bin" / exe), recursive=True),
                    reverse=True,
                )
                candidates.extend(any_matches)

        if user_profile:
            candidates.extend(
                [
                    str(Path(user_profile) / "scoop" / "shims" / exe),
                    str(Path(user_profile) / "scoop" / "apps" / "ffmpeg" / "current" / "bin" / exe),
                ]
            )

        candidates.extend(
            [
                str(Path(prog_data) / "chocolatey" / "bin" / exe),
                *sorted(
                    glob.glob(str(Path(prog_data) / "chocolatey" / "lib" / "ffmpeg*" / "**" / "bin" / exe), recursive=True),
                    reverse=True,
                ),
                str(Path(prog_files) / "ffmpeg" / "bin" / exe),
                str(Path(prog_files_x86) / "ffmpeg" / "bin" / exe),
                str(Path("C:/ffmpeg/bin") / exe),
            ]
        )
        return _first_existing(candidates)

    posix_candidates = [
        f"/opt/homebrew/bin/{name}",
        f"/usr/local/bin/{name}",
        f"/usr/bin/{name}",
    ]
    return _first_existing(posix_candidates)
