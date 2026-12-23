---
name: video-edit-and-generator
description: >-
  Unified multi-agent video production, editing, AI video generation, motion
  graphics, 3D VFX, audio engineering, and automated quality-control skill.
  Use when creating, editing, animating, transcribing, color-grading,
  rendering, or validating videos across YouTube, Reels, TikTok, LinkedIn,
  and custom formats.
---

# Master Video Production, Editing & AI Generation

An integrated, studio-grade video production orchestrator coordinating 8 specialist logical agents, 11 modular subskills, and deterministic Python/Node/FFmpeg validation scripts around a single shared `project-manifest.json` contract.

## 1. Intended Role & Domain
- **Primary Domain**: Multimedia Production, Motion Graphics, 3D VFX & Audio Engineering
- **Target Roles**: Video Production Director, Motion Graphics Engineer, FFmpeg/AV Pipeline Architect
- **Architectural Layer**: Layer 2 (Multi-Agent Media Orchestration)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Creating, editing, animating, transcribing, color-grading, rendering, or validating videos across YouTube, Reels, TikTok, LinkedIn, and custom formats.
- **Explicit Exclusions**:
  - Static image-only generation -> use `image-generate`.
  - Claiming a render succeeded without running `render_validator.py` (Checks 1–16) and visually inspecting extracted frames / contact sheets.

## 3. Real-Time Execution & Research Workflow

### Step 1: Mandatory Environment Pre-Flight
Run from the workspace using the installed skill path (or `<skill_dir>/scripts/env_check.py`):
```powershell
python "C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\scripts\env_check.py"
```
Classifies `ffmpeg`, `ffprobe` (automatically resolving PATH as well as WinGet `Gyan.FFmpeg`, Chocolatey, Scoop, and standard install folders), `node`, `remotion`, `blender`, `comfyui`, `faster-whisper`, `moviepy`, and GPU/VRAM (see `references/installation.md`).

### Step 2: Intelligent Task Routing
| User Intent / Task | Primary Subskills | Default Engine |
|---|---|---|
| **New video from idea / script** | `video-planning` -> `audio-production` -> `remotion-motion-graphics` / `ffmpeg-processing` | Remotion or FFmpeg |
| **Edit / trim / merge / reframe** | `video-editing`, `ffmpeg-processing`, `platform-export` | FFmpeg + FFprobe (or VN MCP when editing a VN project) |
| **AI video / B-roll / I2V** | `ai-video-generation`, `ffmpeg-processing` | ComfyUI (GPU) or API Adapter |
| **Explainer / kinetic typography** | `video-planning`, `remotion-motion-graphics`, `subtitles` | Remotion (React) / HyperFrames |
| **3D animation / VFX** | `blender-vfx`, `cinematic-color-grading` | Blender CLI (`--background --python`) |
| **Voiceover / subtitles / mix** | `audio-production`, `subtitles`, `ffmpeg-processing` | `faster-whisper`, Kokoro/`edge-tts`, `loudnorm` |
| **Validate / QA existing render** | `video-quality-control` | `render_validator.py` + Visual Contact Sheet |

### Step 3: Multi-Agent Manifest & Subskill Execution
Coordinate via `templates/project-manifest.json` (`project_name`, `aspect_ratio`, `resolution`, `fps`, `duration_sec`, `scenes[]`, `audio_tracks[]`, `subtitles`, `render_settings`, `qa_results`). Load only the required subskill from `./subskills/<name>/SKILL.md`. Use `search_web` if verifying new Remotion, FFmpeg filter, or ComfyUI node APIs.

### Step 4: Automated 16-Point QA Gate & Visual Contact-Sheet Inspection
```powershell
python "C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\scripts\render_validator.py" path/to/output.mp4 --contact-sheet reports/contact_sheet.png
```
Inspect `reports/contact_sheet.png` directly with `read_file` (see `references/quality-assurance.md`).

## 4. Real-Time Video Editor Standards
- **Capability-Matched Engines**: Never force Blender or ComfyUI when FFmpeg, Remotion, or an NLE (such as VN) solves the task faster and deterministically.
- **Beat-Synced Pacing & Continuous Motion**: For Reels, Shorts, and promo teasers, target `<= 2.5s` average shot length aligned to musical beats (`<= 0.15s` delta), with continuous intra-shot motion on 100% of shots (zero frozen slideshows; Check 16 requires `>= 15%` active intervals `MAD >= 1.5`).
- **Typographic Hierarchy & Safe Framing**: Never dump long single-font lines edge-to-edge. Use multi-layer/two-tone hierarchy, ghost depth, explicit `\n` wrapping (`<= 12` chars/line at headline size), `shadowColor` + `shadowBlur` or contrast scrims, and stay inside `9:16` safe zones (`x ∈ [0.06, 0.94]`, `y ∈ [0.14, 0.80]`).
- **Audio Normalization**: Enforce EBU R128 loudness (`-14.0 ± 2.5 LUFS`, true peak `<= -0.5 dBTP`, zero long dead-air gaps) via FFmpeg `loudnorm` on all final mixes.
- **VN MCP Editing Rules**: Never apply `set_keyframes` to main-track images (`unsupportedEffects=["keyframes"]` -> use `set_clip_zoom` + `set_clip_fx`), follow `add_overlay -> set_clip_appearance -> set_mask -> set_animation/set_keyframes`, never use `scale` keyframes on text, avoid square `border` on rounded `cornerRadius` masks (use `border.width=0` or a rounded backing pill), keep `set_cover` automatic unless an opening 2-frame cover flash is intended, verify `unsupportedEffects` is empty (`[]`) on **main-track** clips in `get_project`, and visually verify overlay/text `animation`/`keyframes` tags via `preview_frames` / contact sheet (see `references/motion-design.md` and `subskills/video-editing/SKILL.md`).

## 5. Verification Gates & Quality Standards
- [ ] `env_check.py` executed before planning renders (`ffmpeg`/`ffprobe` verified).
- [ ] `render_validator.py --contact-sheet` executed on the actual output file returning `verdict: "PASS"` (exit code `0`) across all 16 checks (`ffmpeg` missing always fails with `REJECT`).
- [ ] Contact sheet and peak-text frames visually inspected via `read_file` (zero clipped glyphs, safe-zone compliance, clean logo/poster compositing, and reference parity).
- [ ] Frame-accurate A/V sync, `-14 LUFS` loudness, and beat-cut alignment verified.

## 6. Anti-Patterns & Edge Cases
- **Unverified Renders**: Never report a video complete based solely on export exit code 0 without running `render_validator.py` AND inspecting rendered frames/contact sheet.
- **Frozen Slideshows & Silent LUFS Drift**: Never ship static multi-second holds without camera/overlay motion or quiet unmastered audio (`-20 LUFS` drones).
- **Missing References**: Consult `./references/` (`architecture.md`, `production-pipeline.md`, `quality-assurance.md`, `motion-design.md`) when debugging pipeline stages.

## 7. 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Cross-Skill Studio Orchestration**:
  - Hand off real-time WebGL/WebGPU/Blender/Gaussian Splatting scenes to **`3d`**.
  - Hand off static hero frames, posters, and thumbnails to **`image-generate`**.
  - Pair **`playwright-cli`** for automated headless preview capture & visual verification of Remotion/HyperFrames web compositions.
- **Programmatic Video-as-Code**: Model edits declaratively in `project-manifest.json` with deterministic seeds so any cut, caption, or aspect-ratio variant (`16:9`, `9:16`, `1:1`) re-renders reproducibly from Git history.
- **Color Management & HDR-Ready Hygiene**: Keep SDR web masters strictly tagged `BT.709` (no accidental washed-out log exports); tone-map HDR (`PQ`/`HLG`) sources deliberately before compositing overlays so graphics never blow out.
- **Modern Delivery Codec Ladder**: Export universal **`H.264` (`yuv420p`, `-movflags +faststart`)** alongside optional **`AV1`/`HEVC`** high-efficiency tiers, with **48 kHz AAC-LC/PCM** mastered audio.
- **Creative Differentiators**: Anchor the opening `0–1.5s` with a visual/kinetic hook, layer depth via subtle parallax + two-tone typography, cut on transient energy peaks, and reserve motion restraint (purposeful holds/micro-drifts) so high-impact beats actually land.
- **AI Provenance & Ethics**: Respect C2PA/AI-content labeling, verify explicit consent before voice or likeness cloning, and default to licensed/royalty-free audio stems.
