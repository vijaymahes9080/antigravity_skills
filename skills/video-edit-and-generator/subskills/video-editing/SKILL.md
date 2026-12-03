---
name: video-editing
description: >-
  Cutting, trimming, timeline editing, multi-track editing, transitions,
  speed ramping, beat synchronization, multi-format reframing, highlight
  extraction, and OpenTimelineIO interchange. Lead agent: Video Editing Agent.
---

# Professional Video Editing

## Covered Capabilities
- Video Cutting and Trimming (`-ss`, `-to`, frame-accurate)
- Timeline & Multi-track Editing (`editing-plan.md` / OpenTimelineIO `.otio`)
- Transitions (`xfade` crossfade, wipe, slide, J/L-cuts)
- Speed Ramping (`setpts`, `atempo`) & Beat Synchronization
- Multi-format Reframing (16:9 ↔ 9:16 ↔ 1:1) & Automated Highlight Extraction

## Workflow
1. **Inspect All Source Clips:** Run `python ../../scripts/media_inspector.py <clip>` to record exact `width`, `height`, `fps`, `pix_fmt`, and `duration_sec`.
2. **Build EDL:** Document cuts, in/out points, and tracks (`V1`, `V2`, `A1`, `A2`) in `../../templates/editing-plan.md`. Export `.otio` if `opentimelineio` is installed and NLE interchange is requested.
3. **Conform Streams:** Normalize `fps`, `sar=1:1`, `yuv420p`, and audio sample rate (`48000 Hz`) before concatenating or applying `xfade`.
4. **Beat Sync:** Align cut timestamps to beat markers (via audio onset detection or manual BPM grid: `60 / BPM` seconds per beat).
5. **Highlight Extraction:** Combine audio energy peaks + scene-change detection (`select='gt(scene,0.35)'`) or transcript keyword scoring to extract short-form clips.
