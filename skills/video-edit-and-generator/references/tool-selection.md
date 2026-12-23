# Capability-Based Tool & Technology Selection

Never force every technology into every task. Select the simplest, most deterministic tool that satisfies the job and matches verified local capabilities from `env_check.py`.

## 1. Decision Matrix

| Operation | Primary Choice | Secondary / Fallback | When to Avoid |
|---|---|---|---|
| **Media Inspection** | `ffprobe` (`media_inspector.py`) | Python `wave` / `struct` (limited) | Never guess codecs, FPS, or duration |
| **Cut, Trim, Merge, Encode** | `ffmpeg` CLI | MoviePy (only for Python frame logic) | Avoid Remotion/Blender for pure NLE cuts |
| **Explainer / Kinetic Type / UI** | **Remotion** (React + TS) | **HyperFrames** (HTML/CSS/GSAP) or FFmpeg `drawtext` | Avoid Blender for flat 2D typography |
| **Web Animation (No React)** | **HyperFrames** (HTML/CSS/GSAP) | Remotion | Avoid when React state/components are already used |
| **3D Scenes / Product Turntable** | **Blender** (`--background --python`) | Remotion Three.js (`@remotion/three`) | Avoid Blender for simple 2D slides |
| **AI Video (T2V / I2V)** | **ComfyUI** (Wan 2.1 / LTX-Video) | Explicit user-configured Cloud API | Never attempt local diffusion without ≥8 GB VRAM GPU |
| **Batch Python Automation** | **Python + FFmpeg** | **MoviePy 2.x** | Avoid MoviePy for simple transcodes (too slow) |
| **Timeline Interchange** | **OpenTimelineIO** (`.otio`) | `editing-plan.md` JSON/Markdown | Not needed for single-render social exports |
| **Speech-to-Text & Captions** | `faster-whisper` / `whisper.cpp` | User-provided `.srt`/`.vtt` | Never fabricate timestamps without audio analysis |
| **Voiceover (TTS)** | **Kokoro-TTS** (local) / `edge-tts` (online) | User-configured API (ElevenLabs/OpenAI) | Never claim API TTS works without credentials |
| **Upscaling / Frame Interp** | **Real-ESRGAN / RIFE** (GPU) | FFmpeg `lanczos` + `minterpolate` (CPU) | Avoid neural upscaling on CPU-only hosts |
| **Quality Assurance** | `render_validator.py` (FFprobe + FFmpeg 16-Point Gate + Contact Sheet) | None — missing FFmpeg emits `REJECT` | **Never skip QA** |

---

## 2. Environment-Aware Fallback Rules

1. **No GPU / Low VRAM (< 8 GB):**
   - Disable local ComfyUI video diffusion and neural upscaling/RIFE.
   - Route "AI video" requests to either: (a) an explicitly configured cloud provider adapter, or (b) procedural Remotion/HTML5/FFmpeg motion graphics with curated/stock imagery.
2. **No Blender Installed:**
   - Route 3D-style requests to Remotion CSS 3D transforms / Three.js WebGL (if Node+Chromium available) or report Blender as unavailable.
3. **No Remotion / Node Installed:**
   - Route motion graphics to FFmpeg `drawtext` / `overlay` / `zoompan` filtergraphs or MoviePy.
4. **No FFmpeg Installed:**
   - Report `ffmpeg` as `MISSING_REQUIRED` in `env_check.py`, provide exact install command (`winget install Gyan.FFmpeg` / `apt install ffmpeg` / `brew install ffmpeg`), reject renders in `render_validator.py`, and never fabricate render outputs.
