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
  - Claiming a render succeeded without running `render_validator.py` on the actual output file.

## 3. Real-Time Execution & Research Workflow

### Step 1: Mandatory Environment Pre-Flight
```powershell
python .agent/skills/video-edit-and-generator/scripts/env_check.py
```
Classifies `ffmpeg`, `ffprobe`, `node`, `remotion`, `blender`, `comfyui`, `faster-whisper`, `moviepy`, and GPU/VRAM (see `references/installation.md`).

### Step 2: Intelligent Task Routing
| User Intent / Task | Primary Subskills | Default Engine |
|---|---|---|
| **New video from idea / script** | `video-planning` -> `audio-production` -> `remotion-motion-graphics` / `ffmpeg-processing` | Remotion or FFmpeg |
| **Edit / trim / merge / reframe** | `video-editing`, `ffmpeg-processing`, `platform-export` | FFmpeg + FFprobe |
| **AI video / B-roll / I2V** | `ai-video-generation`, `ffmpeg-processing` | ComfyUI (GPU) or API Adapter |
| **Explainer / kinetic typography** | `video-planning`, `remotion-motion-graphics`, `subtitles` | Remotion (React) / HyperFrames |
| **3D animation / VFX** | `blender-vfx`, `cinematic-color-grading` | Blender CLI (`--background --python`) |
| **Voiceover / subtitles / mix** | `audio-production`, `subtitles`, `ffmpeg-processing` | `faster-whisper`, Kokoro/`edge-tts`, `loudnorm` |
| **Validate / QA existing render** | `video-quality-control` | `render_validator.py` |

### Step 3: Multi-Agent Manifest & Subskill Execution
Coordinate via `templates/project-manifest.json` (`project_name`, `aspect_ratio`, `resolution`, `fps`, `duration_sec`, `scenes[]`, `audio_tracks[]`, `subtitles`, `render_settings`, `qa_results`). Load only the required subskill from `./subskills/<name>/SKILL.md`. Use `search_web` if verifying new Remotion, FFmpeg filter, or ComfyUI node APIs.

### Step 4: Automated 15-Point QA Gate
```powershell
python .agent/skills/video-edit-and-generator/scripts/render_validator.py path/to/output.mp4
```

## 4. Efficiency, Effectiveness & Creativity
- **Capability-Matched Engines**: Never force Blender or ComfyUI when FFmpeg or Remotion solves the task faster and deterministically.
- **Audio Normalization**: Enforce EBU R128 loudness (`-14 LUFS`) via FFmpeg `loudnorm` on all final mixes.

## 5. Verification Gates & Quality Standards
- [ ] `env_check.py` executed before planning renders.
- [ ] `render_validator.py` executed on the actual output file with 0 critical QA failures.
- [ ] Frame-accurate A/V sync and platform-appropriate aspect ratio/codec verified via `ffprobe`.

## 6. Anti-Patterns & Edge Cases
- **Unverified Renders**: Never report a video complete based solely on exit code 0 without inspecting `ffprobe` / `render_validator.py` output.
- **Missing References**: Consult `./references/` (`architecture.md`, `production-pipeline.md`, `quality-assurance.md`) when debugging pipeline stages.
