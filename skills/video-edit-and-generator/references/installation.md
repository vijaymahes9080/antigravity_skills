# Installation & Environment Validation Guide

## 1. Run Environment Inspection First

```powershell
python "C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\scripts\env_check.py"
```
`env_check.py`, `media_inspector.py`, and `render_validator.py` automatically resolve `ffmpeg` and `ffprobe` from system `PATH` as well as WinGet (`Gyan.FFmpeg`), Chocolatey, Scoop, and standard Windows/POSIX install paths.

## 2. Core Dependencies (Required for Local Rendering & QA)

| Tool | Purpose | Windows Install | macOS Install | Linux (Debian/Ubuntu) |
|---|---|---|---|---|
| **FFmpeg & FFprobe** | Core A/V processing & QA | `winget install Gyan.FFmpeg` | `brew install ffmpeg` | `sudo apt install ffmpeg` |
| **Python 3.10+** | Automation & QA scripts | `winget install Python.Python.3.12` | `brew install python` | `sudo apt install python3 python3-pip` |
| **Node.js 20+ & npm** | Remotion / HyperFrames | `winget install OpenJS.NodeJS.LTS` | `brew install node` | `curl -fsSL https://deb.nodesource.com/setup_20.x \| sudo -E bash -` |

## 3. Optional Specialist Dependencies

Install **only** what the active project requires:

- **Remotion (React Motion Graphics):**
  ```bash
  npx create-video@latest my-video
  npx remotion skills add
  ```
- **HyperFrames (HTML/CSS/GSAP Video):**
  ```bash
  npx hyperframes init
  ```
- **MoviePy 2.x & OpenTimelineIO (Python Editing):**
  ```bash
  pip install "moviepy>=2.0.0" opentimelineio
  ```
- **Speech-to-Text (`faster-whisper`):**
  ```bash
  pip install faster-whisper
  ```
- **Text-to-Speech (`edge-tts` / `kokoro`):**
  ```bash
  pip install edge-tts          # Online Microsoft neural TTS (no API key)
  pip install kokoro soundfile  # Local Apache-2.0 neural TTS
  ```
- **Blender (3D & VFX):**
  `winget install BlenderFoundation.Blender` / `brew install --cask blender` / `sudo apt install blender`
- **ComfyUI (Local AI Video Diffusion — Requires ≥ 8 GB VRAM GPU):**
  Clone `https://github.com/comfyanonymous/ComfyUI` and start with `python main.py --listen 127.0.0.1 --port 8188`.
