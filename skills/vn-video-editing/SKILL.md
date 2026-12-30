---
name: vn-video-editing
description: >-
  End-to-end Pro-Max VN Video Editor MCP skill for recreating reference videos,
  Tamil mass Reels, squad/solo edits, local AI cutouts, dual-video masking,
  beat-synced audio engineering, HDR-to-SDR color grading, SVG backdrop/title
  layering, and automated frame-by-frame visual QA inside VN Desktop.
---

# `vn-video-editing` — Pro-Max End-to-End VN Editor Skill

An exhaustive, battle-tested, production-grade playbook for autonomous video editing inside **VN Video Editor** via the **VN MCP server** (verified live on `VN 0.6.4.282 on windows`). Every rule below was verified in real production renders.

---

## 1. Pre-Flight & Discovery (Always First)
1. Call `get_workspace` — capture VN version, `pro`, `signedIn`, free disk space, and readable folders.
2. Call `list_projects` and `get_project(projectId, view="items")` — never guess clip IDs, durations, or open-editor state.
3. Inspect every source clip/photo with `inspect_media`, `detect_scenes`, and `analyze_audio` **before** planning edits.
4. **Never overwrite the user's original project**: use `duplicate_project` (e.g., `"g - Squad Edit"`) or `create_project` unless explicitly instructed to edit the original.
5. **Editor busy handling (`editor_busy`)**: ask the user before calling `open_project(projectId, replaceCurrent=true)` — VN auto-saves the currently open project first.

---

## 2. Verified VN 0.6.4.282 MCP Tool Parameter Cheat-Sheet

Avoid trial-and-error errors by using these exact verified field names:

| Tool | Exact Verified Parameters | Gotcha / Constraint |
|---|---|---|
| `create_project` | `title`, `aspectRatio`, `open` | Does **not** accept `clips`; call `add_clips` afterward. |
| `add_clips` | `projectId`, `clips: [{path/color, durationSec}]` | SVGs are **rejected** (`unsupported_format`); SVGs must use `add_overlay`. |
| `add_overlay` | `projectId`, `overlays: [{atSec, frame:{x,y,width,height}, path/color, durationSec OR trimStartSec+trimEndSec}]` | Never combine `durationSec` with `trimStartSec`/`trimEndSec`. |
| `add_audio` | `projectId`, `atSec`, `path` OR `musicId` OR `soundEffectId`, `volume`, `fadeOutSec`, `trimStartSec`, `trimEndSec` | Uses `atSec` (not `startSec`). Check `pro` before using `(Pro)` tracks. |
| `add_text` | `projectId`, `atSec`, `durationSec`, `content`, `type: "caption"`, `fontSize`, `color`, `shadowColor`, `shadowBlur`, `x`, `y` | Uses `content` (not `text`). On VN Windows 0.6.4.282, `title`/`subtitle` are rejected — use `type: "caption"`. |
| `set_clip_appearance` | `projectId`, `itemId`, `adjust: {contrast, highlight, shadow, saturation, sharpness, temperature, vignette, brightness}`, `blendMode`, `opacity` | `highlight` is **0–100** (negative values fail!). Singular names: `highlight`, `shadow`, `sharpness`. |
| `set_clip_zoom` | `projectId`, `itemId`, `zoom: "zoom-in" \| "zoom-out" \| ...` | Uses `zoom` (not `mode`). |
| `set_transition` | `projectId`, `itemId`, `type`, `durationSec` | Uses `type` (not `transition`). |
| `set_clip_fx` | `projectId`, `itemId`, `fxId` | Pass `fxId: "none"` to remove FX (`null` is rejected). |
| `set_mask` | `projectId`, `itemId`, `shape`, `x`, `y`, `rotation`, `feather` | Uses `x`/`y` (not `centerX`/`centerY`). Never combine `set_mask` with `x`/`y`/`scale` keyframes. |
| `set_animation` | `projectId`, `itemId`, `in: {id, durationSec}`, `out: {id, durationSec}` | Uses `in.id` / `out.id` (not `type`). Each `durationSec` must be `>= 0.1s` and `<= ~half` the clip duration. |
| `trim_clip` | `projectId`, `itemId`, `durationSec` (photos/colors) OR `trimStartSec`/`trimEndSec` (videos) | Color/photo clips reject `trimEndSec`. |
| `cutout_image` | `inputPath`, `outputDir`, `waitSeconds` | **100% free local AI transparent PNG cutout** — works reliably on portraits & full-body shots. |
| `set_cutout_video` | `projectId`, `itemId`, `enabled: true` | **100% free local AI video cutout** (returns `jobId`; poll `get_job`). |
| `extract_audio` | `inputPath`, `outputDir`, `waitSeconds` | Extracts exact soundtrack (`.m4a`) from reference video. |
| `export_project` | `projectId`, `outputDir`, `resolution` (integer `1080`), `fps` (integer `30`/`60`), `waitSeconds` (`0–50`) | `resolution` is integer `1080`, max `waitSeconds` is `50`. |
| `preview_frames` | `projectId`, `timesSec: [...]`, `maxSize: 480` | `layout: "sheet"` not supported in VN 0.6.4.282. |
| `detect_scenes` | `inputPath` | Uses `inputPath` (not `path`). |

---

## 3. End-to-End Pro-Max Editing Pipeline

### Phase A: Reference & Asset Forensics
1. Analyze reference video (`inspect_media`, `detect_scenes`, `analyze_audio`) — record exact resolution, fps, duration, LUFS, cut structure, and palette.
2. Inspect candidate photos **visually** before placing:
   - Avoid **near-duplicate poses** in consecutive slots.
   - Avoid **back views or clipped limbs** unless specifically needed for a silhouette intro.
   - Prefer highest-resolution, sharp, well-lit solo/squad poses.
3. Extract reference soundtrack cleanly (`extract_audio`) when recreating a reference edit.

### Phase B: Local AI Cutouts & Custom SVGs
1. Generate transparent PNG cutouts with `cutout_image` for **every** foreground photo slot so outdoor clutter (green trees, harsh white walls, sky) never leaks into studio edits.
2. Use custom SVGs (audited with `vn-design svg audit`) for elements VN cannot draw natively:
   - Deep radial studio backdrops + embers (`crimson_bg.svg`, `data-vn-reason="undrawable"`)
   - Bold condensed gradient/glow display typography (`vijay_title.svg`) when text must sit **behind** a cutout layer (VN's text track always renders *above* image/video overlays!).

### Phase C: Correct Layering Order (Bottom → Top)
Always build overlays in strict bottom-to-top z-order:
1. **Main Track (`V1`):** Solid base color (`#000000` intro, `#5C0A0A` crimson backdrop) or base video.
2. **Atmosphere / Backdrop SVG (`V2`):** Radial studio gradient + embers.
3. **Behind-Subject Typography SVG (`V3`):** Massive glowing name (`VIJAY`) rendered strictly *below* the cutout PNGs.
4. **Cutout Subject Overlays (`V4`):** Transparent PNGs / `set_cutout_video` foreground clips with kinetic `set_animation` (`slide-from-left`, `scale-up`, `slide-from-right`, `fade`).
5. **Cinema Letterbox Bars (`V5` — Added LAST!):** Top & bottom `#000000` bars (`8.5%` or `12%` height) strictly on the **highest overlay layer** so legs/limbs never poke over the matte bars!

### Phase D: Beat-Synced Audio & Loudness Discipline
1. Analyze music with `analyze_audio` to pinpoint the **exact drop timestamp** (e.g., `Jalabulajangu` iconic first drop at `6.70s` → `trimStartSec = 6.70 - targetVideoDropSec`).
2. Layer SFX tastefully (`Whoosh` `-0.30s` pre-drop, `Impact` on drop, `Weather/Lightning Strike` on thunder hits).
3. Target **`-13 to -15 LUFS`** integrated and **`truePeakDbtp <= -0.5 dBTP`** (zero clipping).
4. **Trim ALL audio, cinema bars, and overlays strictly to the main-track end time** so there is zero black flash tail!

---

## 4. Battle-Tested Mistakes to Never Repeat
1. **Strobe Flash Spam:** `flash_white` FX fires rapidly across its entire duration (`13 cuts in 1.2s`) — do not leave it at `0.0s` expecting a single flash.
2. **Double-Vision Cutout Ghost:** Never apply `Shake` FX solely to the background video while the `set_cutout_video` foreground overlay stays still — legs/arms split into double vision.
3. **Static Cartoon Lightning SVGs:** Never hold a lightning bolt SVG static for `> 0.3s` over a bright wall — it looks like a neon stick/arrow rather than a real flash.
4. **Cinema Bar Bleed:** Adding cinema bars *before* cutout overlays causes subject limbs to bleed across the black bars — always add bars **last**.
5. **Text-Over-Subject Trap:** VN's `add_text` track always draws *above* overlays. Use an SVG title layer positioned *below* the cutout PNG (or reorder in VN Desktop) when text must sit behind the subject.
6. **Exact Tail Matching:** Always verify `get_project` duration equals the main video duration so music/bars never extend past the picture creating a black tail.
7. **Anti-Repetition Wide/Dance Shot Gate:** Never reuse the same wide banner framing within `5 s` on a Reel/aftermovie — alternate wide, medium/crop, crowd reaction, or masked PiP/`SplitScreen` (`add_overlay` + `set_mask`).
8. **Uniform Rotation Lock:** Verify every image/video matches the reference orientation on the exported contact sheet before finishing (watch for mixed upright/sideways EXIF metadata).

---

## 5. Editor Pro Max Multi-Layer Recipe (VN MCP)
- **Strict Z-Order (`V1→V5`, `A1→A2`):** `V1` Beat-synced main track → `V2` Masked PiP / `SplitScreen` / `ColorWash` overlays → `V3` Motivated VFX (`zoom-blur`, `fade-white`, `dissolve` — zero strobe spam) → `V4` Safe-zone `LowerThird` / `AnimatedTitle` (`shadowColor` + `shadowBlur`) → `V5` Cinema letterbox bars (added **last**).
- **Audio & SFX Layering:** `A1` Master soundtrack (`-14 to -16 LUFS`, `truePeak <= -0.5 dBTP`) + `A2` Pre-drop `Whoosh` (`-0.30 s`) & `Impact` hits on peak energy beats with J-cut / L-cut continuity.
- **Reference-Recreation & 3D Hybrid Checklist:** Always inspect the reference video's energy peaks + orientation **before** choosing any clip. When 3D/AI B-roll is requested, render matching `fps`/`aspectRatio`/`bt709` shots first and composite into `V2` overlays with `set_mask` + matched color grade so live footage and 3D blend seamlessly.

---

## 6. Mandatory Verification Gate Before Completing
1. Call `get_project` — confirm zero dead black tail and exact duration match.
2. Run `inspect_media` on the **exported MP4** (not just project previews!) and visually inspect key frames across every act with `read_file`.
3. Run `analyze_audio` on the exported MP4 — verify peak sync timestamps, zero silences, LUFS, and `truePeakDbtp`.
4. Be 100% honest about any remaining visual differences between reference and export.
