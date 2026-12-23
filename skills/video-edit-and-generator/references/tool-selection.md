# Capability-Based Tool Selection, Codec Ladders & Windows Quoting

Never force every technology into every task. Select the simplest, most deterministic tool that satisfies the job and matches verified local capabilities from `scripts/env_check.py`.

## 1. Decision Matrix

| Operation | Primary Choice | Secondary / Fallback | When to Avoid |
|---|---|---|---|
| **Media Inspection** | `ffprobe` (`scripts/media_inspector.py`) | Python `wave` / `struct` (limited) | Never guess codecs, FPS, or duration |
| **Cut, Trim, Merge, Encode** | `ffmpeg` CLI | MoviePy (only for Python frame logic) | Avoid Remotion/Blender for pure NLE cuts |
| **Explainer / Kinetic Type / UI** | **Remotion** (React + TS) | **HyperFrames** (HTML/CSS/GSAP) or FFmpeg `drawtext` | Avoid Blender for flat 2D typography |
| **Web Animation (No React)** | **HyperFrames** (HTML/CSS/GSAP) | Remotion | Avoid when React state/components are already used |
| **3D Scenes / Product Turntable** | **Blender** (`--background --python`) | Hand off to `3d` skill / `@remotion/three` | Avoid Blender for simple 2D slides |
| **AI Video (T2V / I2V)** | **ComfyUI** (Wan 2.1 / LTX-Video) | Explicit user-configured Cloud API | Never attempt local diffusion without `>= 8 GB` VRAM GPU |
| **Batch Python Automation** | **Python + FFmpeg** | **MoviePy 2.x** | Avoid MoviePy for simple transcodes (too slow) |
| **Timeline Interchange** | **OpenTimelineIO** (`.otio`) | `editing-plan.md` JSON/Markdown | Not needed for single-render social exports |
| **Speech-to-Text & Captions** | `faster-whisper` / `whisper.cpp` | User-provided `.srt`/`.vtt` | Never fabricate timestamps without audio analysis |
| **Voiceover (TTS)** | **Kokoro-TTS** (local) / `edge-tts` (online) | User-configured API (ElevenLabs/OpenAI) | Never claim API TTS works without credentials |
| **Upscaling / Frame Interp** | **Real-ESRGAN / RIFE** (GPU) | FFmpeg `lanczos` + `minterpolate` (CPU) | Avoid neural upscaling on CPU-only hosts |
| **Quality Assurance** | `scripts/render_validator.py` (16-Point Gate) | None — missing FFmpeg emits `REJECT` | **Never skip QA** |

## 2. Modern Delivery Codec Ladder (H.264 Universal + SVT-AV1 Tier)
- **Universal Web / Social Tier (`H.264`)**: Always produce a baseline universal MP4 with `yuv420p` and `-movflags +faststart` (moves `moov` atom to file head for instant web/mobile streaming):
  ```bash
  ffmpeg -i master.mov -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -ar 48000 deliver_h264.mp4
  ```
- **High-Efficiency Tier (`AV1` via `libsvtav1`)**: For high-bitrate 4K web streaming or low-bandwidth archives (~30–40% smaller than H.264 at equivalent VMAF):
  ```bash
  ffmpeg -i master.mov -c:v libsvtav1 -preset 6 -crf 28 -pix_fmt yuv420p10le -svtav1-params tune=0:film-grain=4 -movflags +faststart -c:a libopus -b:a 128k deliver_av1.mp4
  ```

## 3. Windows PowerShell FFmpeg Quoting Traps
Running FFmpeg inside Windows PowerShell 5.1 trips over three silent quoting bugs:
1. **`drawtext` Drive Letters & Colons**: Windows paths like `C:\Windows\Fonts\arial.ttf` break `fontfile=` parsing unless colons are escaped (`fontfile='C\:/Windows/Fonts/arial.ttf'`) or forward-slashed relative paths (`fontfile='assets/fonts/Inter-Bold.ttf'`) are used.
2. **Semicolons & Stream Labels in `-filter_complex`**: PowerShell treats unquoted `;` as a command separator and strips double quotes inside expressions. Write complex multi-track graphs to `build/filter.txt` and pass `-filter_complex_script build/filter.txt` (or invoke `subprocess.run([...])` with a list from Python—zero shell parsing!).
3. **UTF-8 Text Files (`textfile=`)**: Passing multi-line captions via `drawtext=text=...` breaks on apostrophes and newlines; write captions to a UTF-8 file and use `textfile='build/caption.txt':reload=0`.

## 4. Environment-Aware Fallback Rules
1. **No GPU / Low VRAM (`< 8 GB`)**: Disable local ComfyUI video diffusion and neural upscaling/RIFE; route to configured cloud adapters or deterministic Remotion/HyperFrames/FFmpeg motion graphics.
2. **No Blender Installed**: Route 3D-style requests to `@remotion/three` / `3d` WebGL renders or report Blender unavailable.
3. **No Remotion / Node Installed**: Route motion graphics to FFmpeg `drawtext` / `overlay` / `zoompan` filtergraphs or MoviePy.
4. **No FFmpeg Installed**: Report `ffmpeg` as `MISSING_REQUIRED` in `env_check.py`, provide `winget install Gyan.FFmpeg` / `apt install ffmpeg` / `brew install ffmpeg`, reject renders in `render_validator.py`, and never fabricate outputs.
