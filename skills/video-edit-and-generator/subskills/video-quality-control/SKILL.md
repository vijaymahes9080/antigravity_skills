---
name: video-quality-control
description: >-
  Automated 15-point technical render validation, A/V sync verification,
  black/freeze frame detection, EBU R128 loudness check, and QA report
  generation. Lead agent: Quality Assurance Agent.
---

# Video Quality Control (QA Gate)

## Covered Capabilities
- Render Validation (codec, resolution, FPS, duration, full decode)
- Synchronization, Defect Detection (`blackdetect`, `freezedetect`), Audio Clipping (`ebur128`)
- Accessibility & Subtitle Timing Validation
- Report Generation (`reports/video_quality_report.md`)

## Mandatory Execution
```bash
python ../../scripts/render_validator.py <rendered_video.mp4> \
  --manifest <project-manifest.json> \
  --subtitles <captions.srt> \
  --report reports/video_quality_report.md
```
If the verdict is `REJECT`, inspect `checks` and `notes`, fix the upstream stage, re-render, and re-run `render_validator.py` until `PASS`. See `../../references/quality-assurance.md`.
