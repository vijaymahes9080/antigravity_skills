#!/usr/bin/env python3
"""15-point automated video render validator and QA report generator."""

from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
from typing import Any

from media_inspector import inspect_media
from project_validator import validate_manifest


def _parse_srt_issues(srt_path: str, video_duration: float | None) -> list[str]:
    """Validate SRT timestamp monotonicity, overlaps, and bounds."""
    if not os.path.isfile(srt_path):
        return [f"Subtitle file not found: {srt_path}"]

    with open(srt_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    pattern = re.compile(r"(\d{2}):(\d{2}):(\d{2})[,.](\d{3})\s*-->\s*(\d{2}):(\d{2}):(\d{2})[,.](\d{3})")
    issues: list[str] = []
    prev_end = 0.0
    matches = list(pattern.finditer(content))
    if not matches:
        return ["No valid SRT timestamp cues found."]

    for idx, m in enumerate(matches, start=1):
        h1, m1, s1, ms1, h2, m2, s2, ms2 = map(int, m.groups())
        start = h1 * 3600 + m1 * 60 + s1 + ms1 / 1000.0
        end = h2 * 3600 + m2 * 60 + s2 + ms2 / 1000.0
        if end <= start:
            issues.append(f"Cue {idx}: end ({end:.3f}s) <= start ({start:.3f}s)")
        if start < prev_end - 0.001:
            issues.append(f"Cue {idx}: overlaps previous cue ({start:.3f}s < {prev_end:.3f}s)")
        if video_duration and end > video_duration + 0.5:
            issues.append(f"Cue {idx}: exceeds video duration ({end:.2f}s > {video_duration:.2f}s)")
        prev_end = end
    return issues


def _run_ffmpeg_qa(video_path: str, has_audio: bool) -> dict[str, Any]:
    """Run full decode, blackdetect, freezedetect, and ebur128 checks."""
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return {"available": False}

    # 1. Full decode + blackdetect + freezedetect
    v_cmd = [
        ffmpeg,
        "-v",
        "info",
        "-i",
        video_path,
        "-vf",
        "blackdetect=d=0.5:pix_th=0.10,freezedetect=n=-60dB:d=2.0",
        "-f",
        "null",
        "-",
    ]
    v_proc = subprocess.run(v_cmd, capture_output=True, text=True, timeout=180, check=False)
    v_log = v_proc.stderr or ""

    black_events = re.findall(r"black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)", v_log)
    freeze_events = re.findall(r"freeze_start:([\d.]+).*?freeze_duration:([\d.]+)", v_log)

    # Error-only decode pass for corrupted frames
    err_cmd = [ffmpeg, "-v", "error", "-i", video_path, "-f", "null", "-"]
    err_proc = subprocess.run(err_cmd, capture_output=True, text=True, timeout=180, check=False)
    decode_errors = [line for line in (err_proc.stderr or "").splitlines() if line.strip()]

    lufs: float | None = None
    true_peak: float | None = None
    if has_audio:
        a_cmd = [ffmpeg, "-i", video_path, "-af", "ebur128=peak=true", "-f", "null", "-"]
        a_proc = subprocess.run(a_cmd, capture_output=True, text=True, timeout=180, check=False)
        a_log = a_proc.stderr or ""
        i_match = re.findall(r"I:\s*(-?[\d.]+)\s+LUFS", a_log)
        p_match = re.findall(r"Peak:\s*(-?[\d.]+)\s+dBFS", a_log)
        if i_match:
            lufs = float(i_match[-1])
        if p_match:
            true_peak = float(p_match[-1])

    return {
        "available": True,
        "decode_exit_code": err_proc.returncode,
        "decode_errors": decode_errors,
        "black_events": black_events,
        "freeze_events": freeze_events,
        "integrated_lufs": lufs,
        "true_peak_db": true_peak,
    }


def validate_render(
    video_path: str,
    manifest_path: str | None = None,
    subtitle_path: str | None = None,
    report_path: str | None = None,
    allow_silent: bool = False,
) -> dict[str, Any]:
    """Execute 15-point QA validation and optionally write Markdown report."""
    checks: dict[str, str] = {}
    notes: list[str] = []

    exists = os.path.isfile(video_path) and os.path.getsize(video_path) > 0
    checks["1_file_exists"] = "PASS" if exists else "FAIL"
    if not exists:
        notes.append(f"Output file missing or empty: {video_path}")
        return {"verdict": "REJECT", "checks": checks, "notes": notes}

    manifest: dict[str, Any] = {}
    if manifest_path:
        m_res = validate_manifest(manifest_path, check_assets=True)
        checks["13_missing_assets"] = "PASS" if m_res["ok"] else "FAIL"
        notes.extend(m_res["errors"])
        if os.path.isfile(manifest_path):
            with open(manifest_path, "r", encoding="utf-8") as f:
                manifest = json.load(f)
    else:
        checks["13_missing_assets"] = "SKIP (no manifest)"

    meta = inspect_media(video_path)
    if not meta.get("ok"):
        checks["2_video_codec"] = "FAIL"
        notes.append(meta.get("error", "Media inspection failed"))
        return {"verdict": "REJECT", "checks": checks, "notes": notes}

    vid = meta.get("video") or {}
    aud = meta.get("audio")
    render_cfg = manifest.get("render_settings", {})
    exp_res = manifest.get("resolution", {})

    checks["2_video_codec"] = (
        "PASS"
        if not render_cfg.get("video_codec") or vid.get("codec") == render_cfg.get("video_codec")
        else f"FAIL (got {vid.get('codec')})"
    )
    checks["3_audio_codec"] = (
        "PASS"
        if (allow_silent and not aud)
        or (aud and (not render_cfg.get("audio_codec") or aud.get("codec") == render_cfg.get("audio_codec")))
        else f"FAIL (got {aud.get('codec') if aud else 'none'})"
    )
    checks["4_resolution"] = (
        "PASS"
        if not exp_res or (vid.get("width") == exp_res.get("width") and vid.get("height") == exp_res.get("height"))
        else f"FAIL (got {vid.get('width')}x{vid.get('height')})"
    )
    exp_fps = manifest.get("fps")
    checks["5_frame_rate"] = (
        "PASS"
        if not exp_fps or (vid.get("fps") is not None and abs(vid["fps"] - exp_fps) <= 0.05)
        else f"FAIL (got {vid.get('fps')})"
    )
    exp_dur = manifest.get("duration_sec")
    obs_dur = meta.get("duration_sec")
    checks["6_duration"] = (
        "PASS"
        if not exp_dur or (obs_dur is not None and abs(obs_dur - exp_dur) <= 0.5)
        else f"FAIL (got {obs_dur}s vs {exp_dur}s)"
    )
    checks["7_audio_presence"] = "PASS" if (aud is not None or allow_silent) else "FAIL (no audio stream)"

    if aud and vid.get("duration_sec") and aud.get("duration_sec"):
        av_delta = abs(vid["duration_sec"] - aud["duration_sec"])
        checks["8_av_sync"] = "PASS" if av_delta <= 0.25 else f"WARN (delta {av_delta:.3f}s)"
    else:
        av_delta = 0.0
        checks["8_av_sync"] = "PASS" if allow_silent or aud else "FAIL"

    qa = _run_ffmpeg_qa(video_path, has_audio=aud is not None)
    if qa.get("available"):
        checks["9_black_frames"] = "PASS" if not qa["black_events"] else f"WARN ({len(qa['black_events'])} segments)"
        checks["10_frozen_frames"] = "PASS" if not qa["freeze_events"] else f"WARN ({len(qa['freeze_events'])} segments)"
        tp = qa.get("true_peak_db")
        checks["11_audio_clipping_loudness"] = (
            "PASS" if (not aud or tp is None or tp <= -0.5) else f"WARN (peak {tp} dBFS)"
        )
        checks["14_corrupted_frames"] = "PASS" if not qa["decode_errors"] else f"FAIL ({len(qa['decode_errors'])} errors)"
        checks["15_full_file_decode"] = "PASS" if qa["decode_exit_code"] == 0 else "FAIL"
    else:
        for k in ["9_black_frames", "10_frozen_frames", "11_audio_clipping_loudness", "14_corrupted_frames", "15_full_file_decode"]:
            checks[k] = "SKIP (ffmpeg missing)"

    if subtitle_path:
        s_issues = _parse_srt_issues(subtitle_path, obs_dur)
        checks["12_subtitle_timing"] = "PASS" if not s_issues else f"FAIL ({'; '.join(s_issues[:3])})"
    else:
        checks["12_subtitle_timing"] = "SKIP (no subtitle file)"

    failed = [k for k, v in checks.items() if v.startswith("FAIL")]
    verdict = "PASS" if not failed else "REJECT"

    result = {
        "verdict": verdict,
        "file": os.path.abspath(video_path),
        "metadata": meta,
        "qa_filters": qa,
        "checks": checks,
        "notes": notes,
    }

    if report_path:
        os.makedirs(os.path.dirname(os.path.abspath(report_path)), exist_ok=True)
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        lines = [
            "# Video Quality Assurance Report\n",
            f"- **File:** `{video_path}`",
            f"- **Manifest:** `{manifest_path or 'None'}`",
            f"- **Checked At:** `{now}`",
            f"- **Overall Verdict:** **{verdict}**\n",
            "## Stream Metadata\n",
            f"- **Size:** `{meta.get('file_size_bytes')}` bytes",
            f"- **Video:** `{vid.get('codec')}` `{vid.get('width')}x{vid.get('height')}` @ `{vid.get('fps')}` fps",
            f"- **Audio:** `{aud.get('codec') if aud else 'None'}` ({aud.get('sample_rate') if aud else '-'} Hz)",
            f"- **Duration:** `{obs_dur}` s | **A/V Delta:** `{av_delta:.3f}` s",
            f"- **Loudness:** `{qa.get('integrated_lufs')}` LUFS | **Peak:** `{qa.get('true_peak_db')}` dBFS\n",
            "## 15-Point Validation Results\n",
        ]
        for k, v in checks.items():
            lines.append(f"- **{k}**: `{v}`")
        if notes:
            lines.append("\n## Notes\n")
            for n in notes:
                lines.append(f"- {n}")
        with open(report_path, "w", encoding="utf-8") as rf:
            rf.write("\n".join(lines) + "\n")

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate rendered video quality.")
    parser.add_argument("video", help="Path to rendered video file.")
    parser.add_argument("--manifest", help="Optional path to project-manifest.json.")
    parser.add_argument("--subtitles", help="Optional path to .srt subtitle file.")
    parser.add_argument("--report", default="reports/video_quality_report.md", help="Output Markdown report path.")
    parser.add_argument("--allow-silent", action="store_true", help="Allow video without audio stream.")
    args = parser.parse_args()

    res = validate_render(
        video_path=args.video,
        manifest_path=args.manifest,
        subtitle_path=args.subtitles,
        report_path=args.report,
        allow_silent=args.allow_silent,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
