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
  - Static image-only generation -> route to `image-generate`.
  - Claiming a render succeeded without running `scripts/render_validator.py` (Checks 1–16) and visually inspecting extracted frames / contact sheets.

## 3. Pre-Flight Interrogation & Workflow Integration

### `/grill-me` Before Timeline or Render Execution
Confirm these four production parameters one question at a time (with sensible defaults) before cutting frames or invoking generators:
1. **Target Aspect Ratio & Safe Zones**: `9:16` vertical (`x ∈ [0.06, 0.94]`, `y ∈ [0.14, 0.80]`), `16:9` landscape (`1920x1080` / `4K`), or multi-ratio delivery?
2. **Audio & Loudness Contract**: Standard `-14.0 LUFS` (`<= -0.5 dBTP`) web/social mix with sidechain music ducking, or intentionally silent (`--allow-silent`)?
3. **Engine Tier (Local GPU vs. Deterministic Code)**: Use local ComfyUI/Blender (only when `env_check.py` verifies GPU/tools), or deterministic Remotion/HyperFrames/FFmpeg?
4. **Voice, Likeness & Provenance Consent**: Synthetic preset VO (`Kokoro-TTS` / `edge-tts`) and licensed audio stems only, or user-supplied voice with explicit cloning/C2PA disclosure?

### `/boost` Escalation Triggers
Escalate into multi-agent deep reasoning when resolving:
- **Beat-Synced Multi-Track Ducking**: Aligning transient cuts (`<= 0.15s` delta) alongside `sidechaincompress` envelopes, `44.1 kHz` vs `48 kHz` drift, and VFR-to-CFR stream conformance.
- **Complex Motion Choreography**: Coordinating Remotion `spring()` timing, HyperFrames GSAP seeks, or layered VN MCP overlay/mask/text sequences across multi-scene manifests.
- **HDR-to-SDR Color & Codec Ladders**: Writing `zscale` + Hable tone-mapping filtergraphs (`PQ`/`HLG` -> `Rec.709`) alongside `H.264` + `SVT-AV1` masters.

### `/learn` Incident Capture Triggers
Extract durable project rules whenever a render or edit uncovers:
- **VN MCP `unsupportedEffects` Gotchas**: Main-track `image` `set_keyframes` freezes (use `set_clip_zoom` + `set_clip_fx`), rounded mask + square `border` corner gaps, or `set_cover` 2-frame opening flashes.
- **Typography Wrapping Failures**: Edge-clipped headlines (`> 12` chars at headline size missing `\n`) or missing `shadowBlur` contrast scrims.
- **Windows FFmpeg Filtergraph Traps**: PowerShell 5.1 `;` / `:` parsing failures solved by `-filter_complex_script` or escaped `fontfile` paths.

### `/automatic-choose-skills` Sibling Handoffs
- **`3d`**: Custom Three.js/WebGL/WebGPU scenes, Gaussian splat flythroughs, or Blender Geometry Nodes assets before compositing into a reel.
- **`image-generate`**: Custom hero keyframe posters, thumbnails, or I2V anchor stills before video animation.
- **`playwright-cli`**: Automated headless preview capture and DOM/frame verification of Remotion or HyperFrames web compositions.

## 4. Real-Time Execution & Research Workflow

### Step 1: Mandatory Environment Pre-Flight
Run from this skill directory (or pass the relative path from your repo root):
```powershell
python scripts/env_check.py
```
Classifies `ffmpeg`, `ffprobe` (automatically resolving `PATH`, WinGet `Gyan.FFmpeg`, Chocolatey, Scoop, and standard install folders), `node`, `remotion`, `blender`, `comfyui`, `faster-whisper`, `moviepy`, and GPU/VRAM.

### Step 2: Intelligent Task Routing
| User Intent / Task | Primary Subskills | Default Engine |
|---|---|---|
| **New video from idea / script** | `video-planning` -> `audio-production` -> `remotion-motion-graphics` / `ffmpeg-processing` | Remotion or FFmpeg |
| **Edit / trim / merge / reframe** | `video-editing`, `ffmpeg-processing`, `platform-export` | FFmpeg + FFprobe (or VN MCP) |
| **AI video / B-roll / I2V** | `ai-video-generation`, `ffmpeg-processing` | ComfyUI (GPU) or API Adapter |
| **Explainer / kinetic typography** | `video-planning`, `remotion-motion-graphics`, `subtitles` | Remotion (React) / HyperFrames |
| **3D animation / VFX** | `blender-vfx`, `cinematic-color-grading` | Blender CLI (`--background --python`) |
| **Voiceover / subtitles / mix** | `audio-production`, `subtitles`, `ffmpeg-processing` | `faster-whisper`, Kokoro/`edge-tts`, `loudnorm` |
| **Validate / QA existing render** | `video-quality-control` | `scripts/render_validator.py` + Contact Sheet |
| **Editable VN project / Style pack / Remake** | `vn-design` + `video-editing` | VN MCP + `vn-design` CLI (`doctor`, `plan`, `build`, `svg audit`, `verify-export`) |

### Step 3: Multi-Agent Manifest & Subskill Execution
Coordinate via `templates/project-manifest.json` (`project_name`, `aspect_ratio`, `resolution`, `fps`, `duration_sec`, `scenes[]`, `audio_tracks[]`, `subtitles`, `render_settings`, `qa_results`). Load only the needed subskill from `./subskills/<name>/SKILL.md`, and consult [editing-plan.md](./templates/editing-plan.md), [storyboard-template.md](./templates/storyboard-template.md), and [quality-report.md](./templates/quality-report.md). Use `search_web` if verifying new Remotion, FFmpeg filter, or ComfyUI node APIs.

### Step 4: Automated 16-Point QA Gate & Visual Contact-Sheet Inspection
```powershell
python scripts/render_validator.py path/to/output.mp4 --contact-sheet reports/contact_sheet.png --report reports/video_quality_report.md
```
Inspect `reports/contact_sheet.png` directly with `read_file` alongside peak-text frames.

## 5. Reference Library (Progressive Disclosure)
Load **only** the reference matching the active pipeline stage:
- **System Topology & 17-Stage Pipeline**: [architecture.md](./references/architecture.md) | [production-pipeline.md](./references/production-pipeline.md)
- **Setup & Tool Selection Matrix**: [installation.md](./references/installation.md) | [tool-selection.md](./references/tool-selection.md)
- **Cinematography, VFR-to-CFR & HDR Tone-Mapping**: [cinematography.md](./references/cinematography.md)
- **Audio Mixing, Ducking & Voice Ethics**: [audio-engineering.md](./references/audio-engineering.md)
- **Motion Design (Remotion / HyperFrames / VN MCP)**: [motion-design.md](./references/motion-design.md)
- **VN-Design Pro-Max Editable NLE Workflow**: Installed sibling skill `vn-design` (`C:\Users\vijay\.gemini\config\skills\vn-design\SKILL.md`) — 8 modes (`create`, `produce`, `refine`, `slice`, `explain`, `recreate`, `make-pack`, `effects-packs`), preset palettes, style packs, and VN-first/SVG-second rule.
- **AI Video Generation & C2PA Provenance**: [generation-workflows.md](./references/generation-workflows.md)
- **16-Point Automated QA & Visual Inspection**: [quality-assurance.md](./references/quality-assurance.md)

## 6. Real-Time Video Editor Standards & 2026–2040 Invariants
- **Capability-Matched Engines**: Never force Blender or ComfyUI when FFmpeg, Remotion, or an NLE solves the task faster and deterministically.
- **Beat-Synced Pacing & Continuous Motion**: For Reels, Shorts, and promo teasers, target `<= 2.5s` average shot length aligned to musical beats (`<= 0.15s` delta), with continuous intra-shot motion on 100% of shots (Check 16 requires `>= 15%` active intervals `MAD >= 1.5`).
- **Typographic Hierarchy & Safe Framing**: Use multi-layer/two-tone hierarchy, explicit `\n` wrapping (`<= 12` chars/line at headline size), `shadowColor` + `shadowBlur` or contrast scrims, and `9:16` safe margins (`x ∈ [0.06, 0.94]`, `y ∈ [0.14, 0.80]`).
- **Programmatic Video-as-Code**: Store edits declaratively in `project-manifest.json` with deterministic seeds so any cut, caption, or aspect-ratio variant (`16:9`, `9:16`, `1:1`) reproduces cleanly from Git.
- **Modern Delivery Codec Ladder & Color Hygiene**: Conform VFR inputs to CFR (`-fps_mode cfr`), tone-map HDR (`PQ`/`HLG`) before compositing, tag SDR web masters strictly `bt709`, and ship universal `H.264` (`yuv420p`, `-movflags +faststart`) alongside optional `SVT-AV1` + `48 kHz` `-14 LUFS` audio.
- **AI Provenance & Likeness Consent**: Preserve or inspect C2PA Content Credentials, declare synthetic segments in metadata, verify explicit consent for voice/likeness cloning, and default to licensed audio stems.
- **Editor Pro Max & Cross-Agent Workflow Matrix**: Support `auto captions` / `word-by-word captions` (Whisper.cpp), `silence detection` / `dead air removal` / `jump cuts`, `J-cut / L-cut`, `speed ramp`, `Ken Burns`, `SplitScreen`, `PictureInPicture`, `ParticleField`, `LowerThird`, `ColorWash`, `sidechaincompress` audio ducking, `chroma key`, `LUTs`, `foley`, and `-14 to -16 LUFS` social delivery presets (`TikTok` / `InstagramReel` / `YouTubeShort` `1080×1920`, `YouTube` `1920×1080`, `Square` `1080×1080`). Compatible reference ecosystems: `soyenriquerocha/editor-pro-max`, `social-media-skills/video-editing-skill`, `tenfoldmarc/video-edit-skill`, and `Rajbharti06/Ultimate-Video-Editing-Skills`.
- **Camera & Lens Control (AI/3D B-Roll)**: `anamorphic lens`, `35mm film grain`, `f/1.8 shallow depth of field`, `dolly zoom`, `low-angle tracking shot`.
- **Lighting & Atmosphere**: `volumetric god rays`, `chiaroscuro lighting`, `subsurface scattering`, `golden hour rim light`, `cinematic color grading`.
- **AI Inpainting Formula**: `"Replace [object] with [new object], matching ambient occlusion, photorealistic reflections, 8k resolution, seamless blend."`
- **Transcript-Driven Editing & Retention Captions**: Cut dead air/fillers via text transcript (Descript / Kapwing / Whisper.cpp); auto-highlight high-impact spoken keywords with dynamic emphasis (CapCut-style retention captions).
- **Creator & Stock SEO Metadata**: Intent-clustered keywords (Moz / Keyword Tool Dominator), YouTube tags (vidIQ), and IPTC/CSV stock tagging (PhotoTag.ai / Pixify Studio).

## 7. Verification Gates & Anti-Patterns
- [ ] `python scripts/env_check.py` executed before planning renders (`ffmpeg`/`ffprobe` verified).
- [ ] `python scripts/render_validator.py --contact-sheet ...` returns `verdict: "PASS"` (exit code `0`) across all 16 checks (`ffmpeg` missing always emits `REJECT`).
- [ ] Contact sheet and peak-text frames visually inspected via `read_file` (zero clipped glyphs, safe-zone compliance, clean logo/poster compositing, zero `set_cover` opening flashes).
- **Anti-Patterns**: Reporting success from export exit code 0 without running `render_validator.py`, shipping frozen slideshows or quiet `-20 LUFS` audio, concatenating un-conformed VFR clips, or calling `set_keyframes` on VN main-track images.
