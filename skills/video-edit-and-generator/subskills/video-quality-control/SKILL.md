---
name: video-quality-control
description: >-
  Automated 16-point technical render validation, A/V sync verification,
  black/freeze frame detection, EBU R128 loudness & silence check, motion-density
  MAD check, visual contact-sheet inspection, and QA report generation.
  Lead agent: Quality Assurance Agent.
---

# Video Quality Control (16-Point QA Gate)

## Covered Capabilities
- Render Validation (codec, resolution, FPS, duration, full decode — rejects if `ffmpeg` is missing)
- Synchronization & Defect Detection (`blackdetect`, `freezedetect` at `-45 dB`)
- Audio Clipping, EBU R128 Target Loudness (`-14.0 ± 2.5 LUFS` or manifest `target_lufs`), & Dead-Air Silence Detection
- Motion Density (`16_motion_density_visual_check` via sampled RGB `MAD`) & Labeled Contact-Sheet Export (`--contact-sheet`)
- Accessibility & Subtitle Timing Validation
- Report Generation (`reports/video_quality_report.md`)

## Mandatory Execution
Run from the workspace using the installed skill path (or `<skill_dir>/scripts/render_validator.py`):
```powershell
python "C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\scripts\render_validator.py" "<rendered_video.mp4>" `
  --manifest "<project-manifest.json>" `
  --subtitles "<captions.srt>" `
  --contact-sheet reports/contact_sheet.png `
  --report reports/video_quality_report.md
```
- Pass `--allow-static` **only** for intentional still-slide decks where `< 15%` active motion is expected.
- Pass `--allow-silent` **only** for intentionally silent exports.

## Mandatory Visual Inspection Protocol
After `render_validator.py` returns `verdict: "PASS"` (exit code `0`), open `reports/contact_sheet.png` (and any peak-text/transition frame grabs) with `read_file` and verify:
1. **Zero Horizontal Text Clipping:** Every character sits inside `x ∈ [0.06, 0.94]` with clean margins; long headlines wrap cleanly with `\n`.
2. **9:16 Safe Zones:** Top `14%` (`y < 0.14`), bottom `20%` (`y > 0.80`), and left/right `6–8%` sides remain free of clipped titles, logos, or QR/CTA cards.
3. **Typography & Scrim Contrast:** Two-tone/multi-layer hierarchy, drop shadows or dark scrims over bright/particle backgrounds, no washed-out text.
4. **Logo & Poster Framing:** Clean aspect preservation (`fit: "fit"`), rounded `rectangle` masks (`border.width=0` to avoid dark corner gaps from square borders) or separate rounded backing pills (no jarring white-box stickers), and clean frames `0–2` (no unintended `set_cover` opening flash).
5. **Reference Parity (when a reference exists):** Compare motion density (`MAD`), shot cadence, transition energy, and `-14 LUFS` beat-synced loudness side-by-side against the reference.

If the verdict is `REJECT` or any visual inspection item fails, fix the upstream timeline/render stage, re-export, and re-run `render_validator.py` until both automated Checks 1–16 and visual inspection pass. See `C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\references\quality-assurance.md`.
