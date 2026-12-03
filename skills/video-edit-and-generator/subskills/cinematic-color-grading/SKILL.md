---
name: cinematic-color-grading
description: >-
  Color correction, cinematic LUT grading, green screen chroma key,
  masking and compositing, video upscaling (Real-ESRGAN / lanczos), and
  frame interpolation (RIFE / minterpolate). Lead agent: Cinematography & VFX.
---

# Color Grading, Compositing & Enhancement

## Covered Capabilities
- Color Correction (`eq`, `colorbalance`, `curves`) & Cinematic Color Grading (`lut3d`)
- Green Screen and Chroma Key (`chromakey`, `colorkey`, `despill`)
- Masking and Compositing (`alphamerge`, `overlay`)
- Video Upscaling (Real-ESRGAN on GPU, FFmpeg `lanczos` + `unsharp` on CPU)
- Frame Interpolation (RIFE on GPU, FFmpeg `minterpolate` on CPU)

## FFmpeg Examples
- **Chroma Key + Despill:**
  `ffmpeg -i fg.mp4 -i bg.mp4 -filter_complex "[0:v]chromakey=0x00FF00:0.12:0.08,despill=green[fg];[1:v][fg]overlay=shortest=1[v]" -map "[v]" out.mp4`
- **Cinematic Contrast & LUT:**
  `ffmpeg -i in.mp4 -vf "eq=contrast=1.06:saturation=1.10,lut3d=film.cube" -pix_fmt yuv420p out.mp4`
- **CPU Upscale Fallback:**
  `ffmpeg -i in.mp4 -vf "scale=1920:1080:flags=lanczos,unsharp=5:5:0.8:3:3:0.4" out.mp4`
