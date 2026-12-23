---
name: video-editing
description: >-
  Cutting, trimming, timeline editing, multi-track editing, transitions,
  speed ramping, beat synchronization, multi-format reframing, highlight
  extraction, real-time NLE/VN craft, and OpenTimelineIO interchange.
  Lead agent: Video Editing Agent.
---

# Professional Video Editing

## Covered Capabilities
- Video Cutting and Trimming (`-ss`, `-to`, frame-accurate)
- Timeline & Multi-track Editing (`editing-plan.md` / OpenTimelineIO `.otio` / VN MCP)
- Kinetic Transitions (`xfade` crossfade, wipe, slide, `zoom-blur`, `rotate-zoom`, `glitch`, J/L-cuts)
- Speed Ramping (`setpts`, `atempo`) & Beat Synchronization
- Multi-format Reframing (16:9 ↔ 9:16 ↔ 1:1) & Existing Poster/Brand Asset Cropping
- Automated Highlight Extraction

## Workflow
1. **Inspect All Source Clips:** Run `python "C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\scripts\media_inspector.py" "<clip>"` to record exact `width`, `height`, `fps`, `pix_fmt`, and `duration_sec`.
2. **Build EDL:** Document cuts, in/out points, and tracks (`V1`, `V2`, `A1`, `A2`) in `../../templates/editing-plan.md`. Export `.otio` if `opentimelineio` is installed and NLE interchange is requested.
3. **Conform Streams:** Normalize `fps`, `sar=1:1`, `yuv420p`, and audio sample rate (`48000 Hz`) before concatenating or applying `xfade`.
4. **Beat-Synced Pacing & Continuous Motion:**
   - Align cut timestamps to beat markers (`<= 0.15s` offset from audio peaks).
   - For Reels, TikToks, and promo teasers, keep average shot length `<= 2.5s` (`0.6s–2.5s`) and ensure 100% of shots have continuous intra-shot motion (zoom, pan, particle/flare drift, or kinetic typography—never frozen multi-second stills).
5. **9:16 Safe Zones, Typography & Asset Cropping:**
   - Keep all text and critical logos inside horizontal safe margins `x ∈ [0.06, 0.94]` and vertical safe zones `y ∈ [0.14, 0.80]`, wrapping `> 12`-char headlines with `\n` so zero characters clip.
   - Repurpose existing posters/brand sheets via tight non-overlapping crop rectangles (`fit: "fit"`) with rounded masks (`border.width=0` or a separate rounded backing pill behind them) rather than repeating plain dot backgrounds.
6. **VN MCP Engine Rules (When Editing in VN):**
   - Never apply `set_keyframes` on main-track `image` clips (`unsupportedEffects=["keyframes"]`); use `set_clip_zoom` + `set_clip_fx` (check `get_resource` `minSec`/`maxSec`) + `set_clip_appearance`.
   - Enforce `add_overlay -> set_clip_appearance -> set_mask -> set_animation/set_keyframes` order; never combine `set_mask` with `x`/`y`/`scale` keyframes; never use `scale` keyframes on text; keep `scale >= 1.35` on panning `screen` overlays; pair `shadowColor` with `shadowBlur`; use exact PostScript font names from `import_fonts`.
   - **Rounded Mask + Square Border Trap:** `set_clip_appearance(border=...)` renders a sharp square border outside `set_mask(shape="rectangle", cornerRadius>0)`, leaving dark corner gaps; set `border.width=0` on masked cards (or use a separate rounded backing pill behind them).
   - **Cover Flash Trap:** `set_cover(path=...)` with a custom still photo prepends 2 frames (`~67ms` at 30fps) at `t=0.0s` of the exported MP4; leave `set_cover` automatic (no `path`/`atSec`) unless an opening cover frame is intended, and always inspect frames `0–2` of the export.
   - Verify via `get_project` that `unsupportedEffects` is empty (`[]` or absent) on **all main-track clips**; on **overlay** and **text** items where VN MCP emits `unsupportedEffects=["animation"]`/`["keyframes"]` metadata tags, visually verify via `preview_frames` and the exported contact sheet that animations and keyframes render across frames.
7. **Highlight Extraction:** Combine audio energy peaks + scene-change detection (`select='gt(scene,0.35)'`) or transcript keyword scoring to extract short-form clips.
