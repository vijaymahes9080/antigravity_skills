---
name: video-edit-and-generator
description: >-
  Unified multi-agent video production, editing, AI video generation, motion
  graphics, 3D VFX, audio engineering, and automated quality-control skill.
  Use when creating, editing, animating, transcribing, color-grading,
  rendering, or validating videos across YouTube, Reels, TikTok, LinkedIn,
  and custom formats.
---

# Video Edit and Generator (`video-edit-and-generator`)

An integrated, studio-grade video production orchestrator for Google Antigravity. It coordinates 8 specialist logical agents, 11 modular subskills, and deterministic Python/Node/FFmpeg validation scripts around a single shared `project-manifest.json` contract.

> **Core Principle:** Never force every tool into every job. Probe the environment first, select the optimal capability-matched engine, maintain frame-accurate synchronization, and never claim a render succeeded without running automated QA on the actual output file.

---

## 1. Environment Pre-Flight (Mandatory First Step)

Before planning or executing any render, inspect the local environment:

```bash
python .agent/skills/video-edit-and-generator/scripts/env_check.py
```

This classifies every tool (`ffmpeg`, `ffprobe`, `node`, `npm`, `remotion`, `blender`, `comfyui`, `faster-whisper`, `moviepy`, `opentimelineio`, GPU/VRAM) as `INSTALLED`, `AVAILABLE_UNCONFIGURED`, `OPTIONAL`, `API_REQUIRED`, or `HARDWARE_DEPENDENT`. See [Installation Guide](./references/installation.md) for setup details.

---

## 2. Intelligent Task Router

Route incoming requests to the appropriate subskills and agents based on user intent:

| User Intent / Task | Primary Subskills | Lead Agents | Default Engine |
|---|---|---|---|
| **New video from idea / script** | `video-planning` → `audio-production` → `remotion-motion-graphics` or `ffmpeg-processing` | Creative Director, Script & Storyboard, Motion/Editing, QA | Remotion or FFmpeg |
| **Edit / trim / merge / reframe footage** | `video-editing`, `ffmpeg-processing`, `platform-export` | Video Editing, Cinematography & VFX, QA | FFmpeg + FFprobe |
| **AI video / B-roll / I2V / restyling** | `ai-video-generation`, `ffmpeg-processing` | AI Generation, Creative Director, QA | ComfyUI (if GPU) or API Adapter |
| **Explainer / kinetic typography / SaaS demo** | `video-planning`, `remotion-motion-graphics`, `subtitles` | Script & Storyboard, Motion Graphics, Audio, QA | Remotion (React) or HyperFrames (GSAP) |
| **3D animation / VFX / compositing** | `blender-vfx`, `cinematic-color-grading` | Cinematography & VFX, Motion Graphics, QA | Blender CLI (`--background --python`) |
| **Voiceover / subtitles / audio mix** | `audio-production`, `subtitles`, `ffmpeg-processing` | Audio Agent, QA | `faster-whisper`, Kokoro/`edge-tts`, FFmpeg `loudnorm` |
| **Color grade / chroma key / upscale** | `cinematic-color-grading`, `ffmpeg-processing` | Cinematography & VFX, QA | FFmpeg (`lut3d`, `chromakey`, `lanczos`) / Real-ESRGAN |
| **Validate / QA an existing render** | `video-quality-control` | Quality Assurance Agent | `render_validator.py` (FFprobe + FFmpeg) |

---

## 3. Multi-Agent Orchestration (8 Logical Agents)

All agents communicate via a shared [Project Manifest](./templates/project-manifest.json) containing `project_name`, `objective`, `aspect_ratio`, `resolution`, `fps`, `duration_sec`, `scenes[]` (with `scene_id`, timestamps, asset paths), `audio_tracks[]`, `subtitles`, `render_settings`, and `qa_results`.

1. **Creative Director** — Interprets intent, selects one of 18 production styles, defines visual/pacing/typography identity.
2. **Script & Storyboard Agent** — Writes scripts, estimates scene durations, produces shot lists and `storyboard-template.md`.
3. **AI Generation Agent** — Crafts prompts, selects local (ComfyUI) or configured API models, enforces character/scene consistency.
4. **Video Editing Agent** — Analyzes source media (`media_inspector.py`), builds EDLs (`editing-plan.md`), performs frame-accurate cuts, speed ramps, beat sync, and reframing.
5. **Motion Graphics Agent** — Builds Remotion React compositions, HTML/CSS/GSAP (HyperFrames) scenes, kinetic typography, and data visualizations.
6. **Audio Agent** — Generates/cleans voiceovers, aligns narration, designs SFX, ducks music, and enforces EBU R128 loudness (`-14 LUFS`).
7. **Cinematography & VFX Agent** — Manages framing, safe margins, Blender 3D/VFX, chroma key, masking, and cinematic color grading.
8. **Quality Assurance Agent** — Executes the 15-point automated QA gate (`render_validator.py`) and generates `reports/video_quality_report.md`. Approves or rejects the deliverable.

Detailed contracts: [Architecture](./references/architecture.md) | [Production Pipeline](./references/production-pipeline.md)

---

## 4. End-to-End Production Pipeline (17 Stages)

```text
USER IDEA → INTENT ANALYSIS → CREATIVE DIRECTION → SCRIPT GENERATION → STORYBOARD
→ SCENE BREAKDOWN → ASSET COLLECTION / AI GEN → VOICEOVER & AUDIO → TIMELINE CONSTRUCTION
→ VIDEO EDITING → MOTION GRAPHICS & VFX → COLOR GRADING → AUDIO MIXING
→ RENDERING → QUALITY ASSURANCE → FINAL VIDEO EXPORT → PLATFORM-SPECIFIC VERSIONS
```

---

## 5. Subskill Directory (Progressive Disclosure)

Load only the subskills needed for the active task:

- **Planning:** [video-planning](./subskills/video-planning/SKILL.md)
- **AI Generation:** [ai-video-generation](./subskills/ai-video-generation/SKILL.md)
- **Editing:** [video-editing](./subskills/video-editing/SKILL.md)
- **Motion Graphics:** [remotion-motion-graphics](./subskills/remotion-motion-graphics/SKILL.md)
- **FFmpeg Core:** [ffmpeg-processing](./subskills/ffmpeg-processing/SKILL.md)
- **3D & VFX:** [blender-vfx](./subskills/blender-vfx/SKILL.md)
- **Audio:** [audio-production](./subskills/audio-production/SKILL.md)
- **Subtitles:** [subtitles](./subskills/subtitles/SKILL.md)
- **Color & Enhancement:** [cinematic-color-grading](./subskills/cinematic-color-grading/SKILL.md)
- **Distribution:** [platform-export](./subskills/platform-export/SKILL.md)
- **Quality Control:** [video-quality-control](./subskills/video-quality-control/SKILL.md)

---

## 6. Reference Manuals & Automation Scripts

- **References:** [architecture.md](./references/architecture.md) · [production-pipeline.md](./references/production-pipeline.md) · [tool-selection.md](./references/tool-selection.md) · [cinematography.md](./references/cinematography.md) · [motion-design.md](./references/motion-design.md) · [audio-engineering.md](./references/audio-engineering.md) · [generation-workflows.md](./references/generation-workflows.md) · [quality-assurance.md](./references/quality-assurance.md) · [installation.md](./references/installation.md)
- **Templates:** [project-manifest.json](./templates/project-manifest.json) · [storyboard-template.md](./templates/storyboard-template.md) · [editing-plan.md](./templates/editing-plan.md) · [quality-report.md](./templates/quality-report.md)
- **Scripts:** [env_check.py](./scripts/env_check.py) · [media_inspector.py](./scripts/media_inspector.py) · [project_validator.py](./scripts/project_validator.py) · [render_validator.py](./scripts/render_validator.py)
