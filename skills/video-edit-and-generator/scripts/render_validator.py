#!/usr/bin/env python3
"""16-point automated video render validator, motion-density analyzer, and QA report generator."""

from __future__ import annotations

import argparse
import datetime
import json
import math
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any

_SCRIPT_DIR = str(Path(__file__).resolve().parent)
if _SCRIPT_DIR not in sys.path:
    sys.path.insert(0, _SCRIPT_DIR)

from ffmpeg_resolver import resolve_binary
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


def _parse_freeze_events(v_log: str, video_duration: float | None) -> list[tuple[str, str]]:
    """Parse freezedetect start/duration pairs, including unclosed freezes ending at EOF."""
    events: list[tuple[str, str]] = []
    pending_start: float | None = None
    for line in v_log.splitlines():
        m_start = re.search(r"freeze_start:\s*([\d.]+)", line)
        if m_start:
            if pending_start is not None:
                prev_end = float(m_start.group(1))
                events.append((f"{pending_start:.3f}", f"{max(0.0, prev_end - pending_start):.3f}"))
            pending_start = float(m_start.group(1))
            continue
        m_dur = re.search(r"freeze_duration:\s*([\d.]+)", line)
        if m_dur and pending_start is not None:
            events.append((f"{pending_start:.3f}", m_dur.group(1)))
            pending_start = None
    if pending_start is not None and video_duration and video_duration > pending_start:
        events.append((f"{pending_start:.3f}", f"{video_duration - pending_start:.3f}"))
    return events


def _parse_silence_events(a_log: str, video_duration: float | None) -> list[tuple[float, float]]:
    """Parse silencedetect start/duration pairs, including unclosed trailing silence."""
    events: list[tuple[float, float]] = []
    pending_start: float | None = None
    for line in a_log.splitlines():
        m_start = re.search(r"silence_start:\s*([\d.]+)", line)
        if m_start:
            pending_start = float(m_start.group(1))
            continue
        m_dur = re.search(r"silence_duration:\s*([\d.]+)", line)
        if m_dur and pending_start is not None:
            events.append((pending_start, float(m_dur.group(1))))
            pending_start = None
    if pending_start is not None and video_duration and video_duration > pending_start:
        events.append((pending_start, video_duration - pending_start))
    return events


def _compute_motion_density(
    ffmpeg: str,
    video_path: str,
    video_duration: float | None,
) -> dict[str, Any]:
    """Compute sampled inter-frame Mean Absolute Difference (MAD) across the timeline."""
    sample_fps = 2.0 if (video_duration is None or video_duration <= 120.0) else 1.0
    w, h = 160, 90
    cmd = [
        ffmpeg,
        "-v",
        "error",
        "-i",
        video_path,
        "-vf",
        f"fps={sample_fps},scale={w}:{h}",
        "-f",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-",
    ]
    proc = subprocess.run(cmd, capture_output=True, timeout=180, check=False)
    raw = proc.stdout or b""
    frame_bytes = w * h * 3
    n_frames = len(raw) // frame_bytes
    if n_frames < 2:
        return {
            "sample_fps": sample_fps,
            "sampled_frames": n_frames,
            "intervals": 0,
            "active_intervals": 0,
            "active_ratio": 0.0,
            "active_pct": 0.0,
            "mean_mad": 0.0,
            "median_mad": 0.0,
            "max_mad": 0.0,
            "interval_mads": [],
        }

    mads: list[float] = []
    try:
        import numpy as np  # type: ignore

        arr = np.frombuffer(raw[: n_frames * frame_bytes], dtype=np.uint8).reshape((n_frames, frame_bytes)).astype(np.int16)
        diffs = np.abs(arr[1:] - arr[:-1])
        mads = [float(x) for x in diffs.mean(axis=1)]
    except ImportError:
        for i in range(n_frames - 1):
            f1 = raw[i * frame_bytes : (i + 1) * frame_bytes]
            f2 = raw[(i + 1) * frame_bytes : (i + 2) * frame_bytes]
            mads.append(sum(abs(a - b) for a, b in zip(f1, f2)) / frame_bytes)

    active = sum(1 for m in mads if m >= 1.5)
    sorted_mads = sorted(mads)
    mid = len(sorted_mads) // 2
    median_mad = sorted_mads[mid] if len(sorted_mads) % 2 == 1 else (sorted_mads[mid - 1] + sorted_mads[mid]) / 2.0
    active_ratio = active / len(mads)
    return {
        "sample_fps": sample_fps,
        "sampled_frames": n_frames,
        "intervals": len(mads),
        "active_intervals": active,
        "active_ratio": round(active_ratio, 4),
        "active_pct": round(active_ratio * 100.0, 1),
        "mean_mad": round(sum(mads) / len(mads), 3),
        "median_mad": round(median_mad, 3),
        "max_mad": round(max(mads), 3),
        "interval_mads": [round(m, 2) for m in mads],
    }


def _generate_contact_sheet(
    ffmpeg: str,
    video_path: str,
    contact_sheet_path: str,
    video_duration: float | None,
    width: int | None,
    height: int | None,
    lufs: float | None,
    motion_info: dict[str, Any],
) -> bool:
    """Export a labeled multi-frame contact sheet PNG for visual QA inspection."""
    out_dir = os.path.dirname(os.path.abspath(contact_sheet_path))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    dur = max(1.0, video_duration or 10.0)
    tile_count = min(16, max(4, int(math.ceil(dur / 2.5))))
    cols = 4
    rows = math.ceil(tile_count / cols)

    with tempfile.TemporaryDirectory() as tmpdir:
        timestamps = [round((dur * i) / max(1, tile_count - 1) if i < tile_count - 1 else max(0.0, dur - 0.1), 2) for i in range(tile_count)]
        # Keep strictly < dur to guarantee frame extraction near end
        timestamps = [min(max(0.0, dur - 0.08), t) for t in timestamps]

        extracted: list[tuple[float, str]] = []
        for idx, ts in enumerate(timestamps):
            frame_file = os.path.join(tmpdir, f"tile_{idx:02d}.png")
            cmd = [
                ffmpeg,
                "-v",
                "error",
                "-ss",
                f"{ts:.3f}",
                "-i",
                video_path,
                "-frames:v",
                "1",
                "-vf",
                "scale=320:320:force_original_aspect_ratio=decrease",
                "-y",
                frame_file,
            ]
            subprocess.run(cmd, capture_output=True, timeout=30, check=False)
            if os.path.isfile(frame_file):
                extracted.append((ts, frame_file))

        if not extracted:
            return False

        try:
            from PIL import Image, ImageDraw, ImageFont  # type: ignore

            imgs = [(ts, Image.open(p).convert("RGB")) for ts, p in extracted]
            tw, th = imgs[0][1].size
            pad = 10
            label_h = 22
            header_h = 46
            sheet_w = cols * (tw + pad) + pad
            sheet_h = header_h + rows * (th + label_h + pad) + pad

            sheet = Image.new("RGB", (sheet_w, sheet_h), (16, 18, 24))
            draw = ImageDraw.Draw(sheet)
            font = ImageFont.load_default()

            lufs_str = f"{lufs:.1f} LUFS" if lufs is not None else "N/A"
            header = (
                f"{os.path.basename(video_path)} | {width or '?'}x{height or '?'} | "
                f"{dur:.2f}s | {lufs_str} | Motion: {motion_info.get('active_pct', 0.0)}% active "
                f"(mean MAD {motion_info.get('mean_mad', 0.0):.2f})"
            )
            draw.rectangle([0, 0, sheet_w, header_h - 4], fill=(28, 32, 42))
            draw.text((12, 14), header, fill=(240, 242, 248), font=font)

            mads = motion_info.get("interval_mads", [])
            sample_fps = float(motion_info.get("sample_fps", 2.0) or 2.0)

            for idx, (ts, im) in enumerate(imgs):
                r, c = divmod(idx, cols)
                x0 = pad + c * (tw + pad)
                y0 = header_h + pad + r * (th + label_h + pad)
                draw.rectangle([x0, y0, x0 + tw, y0 + label_h], fill=(34, 38, 50))
                mad_idx = min(len(mads) - 1, max(0, int(ts * sample_fps))) if mads else -1
                mad_txt = f"MAD {mads[mad_idx]:.1f}" if mad_idx >= 0 else ""
                draw.text((x0 + 6, y0 + 5), f"t={ts:05.2f}s  {mad_txt}", fill=(232, 198, 119), font=font)
                sheet.paste(im, (x0, y0 + label_h))
                draw.rectangle([x0, y0, x0 + tw - 1, y0 + label_h + th - 1], outline=(70, 76, 94), width=1)

            sheet.save(contact_sheet_path)
            return True
        except ImportError:
            # Fallback to FFmpeg tile filter if Pillow is unavailable
            tile_cmd = [
                ffmpeg,
                "-v",
                "error",
                "-i",
                video_path,
                "-vf",
                f"fps={max(0.2, tile_count / dur):.3f},scale=270:-2,tile={cols}x{rows}",
                "-frames:v",
                "1",
                "-y",
                contact_sheet_path,
            ]
            proc = subprocess.run(tile_cmd, capture_output=True, timeout=60, check=False)
            return proc.returncode == 0 and os.path.isfile(contact_sheet_path)


def _run_ffmpeg_qa(
    video_path: str,
    has_audio: bool,
    video_duration: float | None,
) -> dict[str, Any]:
    """Run full decode, blackdetect, freezedetect, ebur128, silencedetect, and motion checks."""
    ffmpeg = resolve_binary("ffmpeg")
    if not ffmpeg:
        return {"available": False}

    # 1. Full decode + blackdetect + freezedetect (-45dB catches H.264 static dither)
    v_cmd = [
        ffmpeg,
        "-v",
        "info",
        "-i",
        video_path,
        "-vf",
        "blackdetect=d=0.5:pix_th=0.10,freezedetect=n=-45dB:d=2.0",
        "-f",
        "null",
        "-",
    ]
    v_proc = subprocess.run(v_cmd, capture_output=True, text=True, timeout=180, check=False)
    v_log = v_proc.stderr or ""

    black_events = re.findall(r"black_start:([\d.]+)\s+black_end:([\d.]+)\s+black_duration:([\d.]+)", v_log)
    freeze_events = _parse_freeze_events(v_log, video_duration)
    freeze_total_sec = round(sum(float(d) for _, d in freeze_events), 3)
    freeze_ratio = round(freeze_total_sec / video_duration, 4) if video_duration and video_duration > 0 else 0.0

    # 2. Error-only decode pass for corrupted frames
    err_cmd = [ffmpeg, "-v", "error", "-i", video_path, "-f", "null", "-"]
    err_proc = subprocess.run(err_cmd, capture_output=True, text=True, timeout=180, check=False)
    decode_errors = [line for line in (err_proc.stderr or "").splitlines() if line.strip()]

    # 3. Audio loudness (ebur128) + silence gap detection
    lufs: float | None = None
    lra: float | None = None
    true_peak: float | None = None
    silence_events: list[tuple[float, float]] = []
    silence_total_sec = 0.0
    if has_audio:
        a_cmd = [
            ffmpeg,
            "-i",
            video_path,
            "-af",
            "ebur128=peak=true,silencedetect=n=-50dB:d=1.5",
            "-f",
            "null",
            "-",
        ]
        a_proc = subprocess.run(a_cmd, capture_output=True, text=True, timeout=180, check=False)
        a_log = a_proc.stderr or ""
        i_match = re.findall(r"I:\s*(-?[\d.]+)\s+LUFS", a_log)
        lra_match = re.findall(r"LRA:\s*([\d.]+)\s+LU", a_log)
        p_match = re.findall(r"Peak:\s*(-?[\d.]+)\s+dBFS", a_log)
        if i_match:
            lufs = float(i_match[-1])
        if lra_match:
            lra = float(lra_match[-1])
        if p_match:
            true_peak = float(p_match[-1])
        silence_events = _parse_silence_events(a_log, video_duration)
        silence_total_sec = round(sum(dur for _, dur in silence_events), 3)

    # 4. Motion density (MAD)
    motion_density = _compute_motion_density(ffmpeg, video_path, video_duration)
    motion_density["freeze_total_sec"] = freeze_total_sec
    motion_density["freeze_ratio"] = freeze_ratio

    return {
        "available": True,
        "ffmpeg_path": ffmpeg,
        "decode_exit_code": err_proc.returncode,
        "decode_errors": decode_errors,
        "black_events": black_events,
        "freeze_events": freeze_events,
        "freeze_total_sec": freeze_total_sec,
        "freeze_ratio": freeze_ratio,
        "integrated_lufs": lufs,
        "lra_lu": lra,
        "true_peak_db": true_peak,
        "silence_events": silence_events,
        "silence_total_sec": silence_total_sec,
        "motion_density": motion_density,
    }


def validate_render(
    video_path: str,
    manifest_path: str | None = None,
    subtitle_path: str | None = None,
    report_path: str | None = None,
    allow_silent: bool = False,
    contact_sheet_path: str | None = None,
    allow_static: bool = False,
) -> dict[str, Any]:
    """Execute 16-point QA validation and optionally write Markdown report + contact sheet."""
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

    qa = _run_ffmpeg_qa(video_path, has_audio=aud is not None, video_duration=obs_dur)
    sheet_generated = False

    if qa.get("available"):
        checks["9_black_frames"] = "PASS" if not qa["black_events"] else f"WARN ({len(qa['black_events'])} segments)"
        checks["10_frozen_frames"] = (
            "PASS"
            if not qa["freeze_events"]
            else f"WARN ({len(qa['freeze_events'])} segments, {qa['freeze_total_sec']:.1f}s)"
        )

        # Check 11: True peak + Integrated LUFS + silent-gap/energy check
        if not aud:
            checks["11_audio_clipping_loudness"] = "PASS (silent allowed)" if allow_silent else "FAIL (no audio stream)"
        else:
            target_lufs = float(render_cfg.get("target_lufs", -14.0))
            lufs_tol = 2.5
            lufs = qa.get("integrated_lufs")
            lra = qa.get("lra_lu")
            tp = qa.get("true_peak_db")
            silence_events = qa.get("silence_events", [])
            silence_total = float(qa.get("silence_total_sec", 0.0) or 0.0)

            audio_failures: list[str] = []
            audio_warns: list[str] = []
            if tp is not None and tp > -0.5:
                audio_failures.append(f"peak {tp:.1f} dBFS > -0.5")
            if lufs is None:
                audio_failures.append("missing LUFS reading")
            elif abs(lufs - target_lufs) > lufs_tol:
                audio_failures.append(f"LUFS {lufs:.1f} outside {target_lufs:.1f}±{lufs_tol:.1f}")

            if obs_dur and obs_dur > 0:
                silence_ratio = silence_total / obs_dur
                if silence_ratio > 0.35:
                    audio_failures.append(f"dead-air silence {silence_ratio * 100:.0f}% > 35%")
                long_interior_gaps = [
                    dur for start, dur in silence_events if dur >= 3.0 and start < max(0.0, obs_dur - 3.5)
                ]
                if long_interior_gaps:
                    audio_failures.append(f"interior silence gap {max(long_interior_gaps):.1f}s >= 3.0s")
                mid_interior_gaps = [
                    dur for start, dur in silence_events if 1.5 <= dur < 3.0 and start < max(0.0, obs_dur - 2.5)
                ]
                if mid_interior_gaps:
                    audio_warns.append(f"interior silence gap {max(mid_interior_gaps):.1f}s")

            if lra is not None and lufs is not None and lra < 0.4 and lufs < -18.0:
                audio_failures.append(f"flat/low-energy audio (LRA {lra:.1f} LU, {lufs:.1f} LUFS)")

            if audio_failures:
                checks["11_audio_clipping_loudness"] = f"FAIL ({'; '.join(audio_failures)})"
            elif audio_warns:
                checks["11_audio_clipping_loudness"] = f"WARN ({'; '.join(audio_warns)})"
            else:
                checks["11_audio_clipping_loudness"] = f"PASS ({lufs:.1f} LUFS, peak {tp} dBFS)"

        checks["14_corrupted_frames"] = "PASS" if not qa["decode_errors"] else f"FAIL ({len(qa['decode_errors'])} errors)"
        checks["15_full_file_decode"] = "PASS" if qa["decode_exit_code"] == 0 else "FAIL"

        # Check 16: Motion density & visual freeze check
        md = qa.get("motion_density", {})
        active_ratio = float(md.get("active_ratio", 0.0))
        active_pct = float(md.get("active_pct", 0.0))
        active_cnt = int(md.get("active_intervals", 0))
        total_cnt = int(md.get("intervals", 0))
        mean_mad = float(md.get("mean_mad", 0.0))
        freeze_ratio = float(qa.get("freeze_ratio", 0.0))

        low_motion = total_cnt > 0 and active_ratio < 0.15
        excessive_freeze = freeze_ratio > 0.50
        if low_motion or excessive_freeze:
            level = "WARN" if allow_static else "FAIL"
            reasons: list[str] = []
            if low_motion:
                reasons.append(f"active {active_pct:.1f}% ({active_cnt}/{total_cnt} intervals MAD>=1.5 < 15%)")
            if excessive_freeze:
                reasons.append(f"frozen {freeze_ratio * 100:.1f}% > 50%")
            checks["16_motion_density_visual_check"] = f"{level} ({'; '.join(reasons)}; mean MAD {mean_mad:.2f})"
        else:
            checks["16_motion_density_visual_check"] = (
                f"PASS ({active_pct:.1f}% active [{active_cnt}/{total_cnt}], mean MAD {mean_mad:.2f}, frozen {freeze_ratio * 100:.1f}%)"
            )

        if contact_sheet_path:
            sheet_generated = _generate_contact_sheet(
                ffmpeg=qa["ffmpeg_path"],
                video_path=video_path,
                contact_sheet_path=contact_sheet_path,
                video_duration=obs_dur,
                width=vid.get("width"),
                height=vid.get("height"),
                lufs=qa.get("integrated_lufs"),
                motion_info=md,
            )
            if not sheet_generated:
                notes.append(f"Failed to generate contact sheet at: {contact_sheet_path}")
    else:
        for k in [
            "9_black_frames",
            "10_frozen_frames",
            "11_audio_clipping_loudness",
            "14_corrupted_frames",
            "15_full_file_decode",
            "16_motion_density_visual_check",
        ]:
            checks[k] = "FAIL (ffmpeg missing)"
        notes.append(
            "FFmpeg binary not found on PATH or standard install locations (WinGet/Chocolatey/Program Files); "
            "cannot verify black/freeze/loudness/decode/motion QA checks."
        )

    if subtitle_path:
        s_issues = _parse_srt_issues(subtitle_path, obs_dur)
        checks["12_subtitle_timing"] = "PASS" if not s_issues else f"FAIL ({'; '.join(s_issues[:3])})"
    else:
        checks["12_subtitle_timing"] = "SKIP (no subtitle file)"

    # Reorder checks cleanly in numerical order 1..16 while preserving all keys
    ordered_keys = sorted(checks.keys(), key=lambda x: int(x.split("_", 1)[0]) if x.split("_", 1)[0].isdigit() else 999)
    ordered_checks = {k: checks[k] for k in ordered_keys}

    failed = [k for k, v in ordered_checks.items() if v.startswith("FAIL")]
    verdict = "PASS" if not failed else "REJECT"

    result: dict[str, Any] = {
        "verdict": verdict,
        "file": os.path.abspath(video_path),
        "metadata": meta,
        "qa_filters": qa,
        "checks": ordered_checks,
        "notes": notes,
    }
    if contact_sheet_path and sheet_generated:
        result["contact_sheet"] = os.path.abspath(contact_sheet_path)

    if report_path:
        os.makedirs(os.path.dirname(os.path.abspath(report_path)), exist_ok=True)
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        md_info = qa.get("motion_density", {}) if qa.get("available") else {}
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
            f"- **Loudness:** `{qa.get('integrated_lufs')}` LUFS | **Peak:** `{qa.get('true_peak_db')}` dBFS | **LRA:** `{qa.get('lra_lu')}` LU",
            f"- **Motion Density:** `{md_info.get('active_pct', 'N/A')}%` active (`MAD >= 1.5`), mean MAD `{md_info.get('mean_mad', 'N/A')}`, frozen `{round(float(qa.get('freeze_ratio', 0.0)) * 100.0, 1)}%`\n",
        ]
        if contact_sheet_path and sheet_generated:
            lines.append(f"- **Contact Sheet:** `{os.path.abspath(contact_sheet_path)}`\n")
        lines.append("## 16-Point Validation Results\n")
        for k, v in ordered_checks.items():
            lines.append(f"- **{k}**: `{v}`")
        if notes:
            lines.append("\n## Notes\n")
            for n in notes:
                lines.append(f"- {n}")
        with open(report_path, "w", encoding="utf-8") as rf:
            rf.write("\n".join(lines) + "\n")

    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate rendered video quality (16-point QA gate).")
    parser.add_argument("video", help="Path to rendered video file.")
    parser.add_argument("--manifest", help="Optional path to project-manifest.json.")
    parser.add_argument("--subtitles", help="Optional path to .srt subtitle file.")
    parser.add_argument("--report", default="reports/video_quality_report.md", help="Output Markdown report path.")
    parser.add_argument("--allow-silent", action="store_true", help="Allow video without audio stream.")
    parser.add_argument("--contact-sheet", help="Optional path to save a labeled visual inspection contact sheet PNG.")
    parser.add_argument(
        "--allow-static",
        action="store_true",
        help="Downgrade Check 16 low-motion/high-freeze failure to WARN (for intentional still-slide decks).",
    )
    args = parser.parse_args()

    res = validate_render(
        video_path=args.video,
        manifest_path=args.manifest,
        subtitle_path=args.subtitles,
        report_path=args.report,
        allow_silent=args.allow_silent,
        contact_sheet_path=args.contact_sheet,
        allow_static=args.allow_static,
    )
    print(json.dumps(res, indent=2))
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
