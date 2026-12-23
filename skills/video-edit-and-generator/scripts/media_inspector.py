#!/usr/bin/env python3
"""Media inspection utility wrapping FFprobe for structured stream metadata."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

_SCRIPT_DIR = str(Path(__file__).resolve().parent)
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from ffmpeg_resolver import resolve_binary


def _parse_fps(rate_str: str | None) -> float | None:
    """Convert FFprobe rational frame rate (e.g. '30000/1001') to float."""
    if not rate_str or rate_str == "0/0":
        return None
    if "/" in rate_str:
        num, den = rate_str.split("/", 1)
        try:
            d = float(den)
            return round(float(num) / d, 3) if d != 0 else None
        except ValueError:
            return None
    try:
        return round(float(rate_str), 3)
    except ValueError:
        return None


def inspect_media(file_path: str) -> dict[str, Any]:
    """Inspect a media file using ffprobe and return normalized metadata."""
    if not os.path.isfile(file_path):
        return {"ok": False, "error": f"File not found: {file_path}"}

    ffprobe = resolve_binary("ffprobe")
    if not ffprobe:
        return {
            "ok": False,
            "error": "ffprobe not found on PATH or standard install locations. Install FFmpeg to inspect media.",
            "file_size_bytes": os.path.getsize(file_path),
        }

    cmd = [
        ffprobe,
        "-v",
        "error",
        "-show_format",
        "-show_streams",
        "-print_format",
        "json",
        file_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30, check=False)
    if proc.returncode != 0:
        return {"ok": False, "error": proc.stderr.strip() or "ffprobe failed"}

    raw = json.loads(proc.stdout)
    fmt = raw.get("format", {})
    streams = raw.get("streams", [])

    video_stream = next((s for s in streams if s.get("codec_type") == "video"), None)
    audio_stream = next((s for s in streams if s.get("codec_type") == "audio"), None)

    return {
        "ok": True,
        "path": os.path.abspath(file_path),
        "file_size_bytes": os.path.getsize(file_path),
        "format_name": fmt.get("format_name"),
        "duration_sec": float(fmt["duration"]) if fmt.get("duration") else None,
        "bit_rate": int(fmt["bit_rate"]) if fmt.get("bit_rate") else None,
        "video": (
            {
                "codec": video_stream.get("codec_name"),
                "width": video_stream.get("width"),
                "height": video_stream.get("height"),
                "pix_fmt": video_stream.get("pix_fmt"),
                "fps": _parse_fps(video_stream.get("r_frame_rate") or video_stream.get("avg_frame_rate")),
                "start_time": float(video_stream.get("start_time", 0.0)),
                "duration_sec": float(video_stream["duration"]) if video_stream.get("duration") else None,
            }
            if video_stream
            else None
        ),
        "audio": (
            {
                "codec": audio_stream.get("codec_name"),
                "sample_rate": int(audio_stream["sample_rate"]) if audio_stream.get("sample_rate") else None,
                "channels": audio_stream.get("channels"),
                "start_time": float(audio_stream.get("start_time", 0.0)),
                "duration_sec": float(audio_stream["duration"]) if audio_stream.get("duration") else None,
            }
            if audio_stream
            else None
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Inspect media file with FFprobe.")
    parser.add_argument("file", help="Path to media file.")
    args = parser.parse_args()

    result = inspect_media(args.file)
    print(json.dumps(result, indent=2))
    return 0 if result.get("ok") else 1


if __name__ == "__main__":
    raise SystemExit(main())
