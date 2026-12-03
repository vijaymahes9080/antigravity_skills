---
name: ffmpeg-processing
description: >-
  Core FFmpeg and MoviePy video/audio processing: trimming, concatenation,
  filtergraphs, overlays, scaling, padding, and H.264/H.265/VP9 encoding.
---

# FFmpeg & Python Media Processing

## Core Operations

### 1. Frame-Accurate Trim
```bash
ffmpeg -y -ss 00:00:02.000 -to 00:00:07.000 -i input.mp4 -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -ar 48000 trimmed.mp4
```

### 2. Safe Concatenation (Mixed Sources)
Normalize resolution, SAR, FPS, and pixel format before `concat` filter:
```bash
ffmpeg -y -i a.mp4 -i b.mp4 -filter_complex \
  "[0:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v0]; \
   [1:v]scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p[v1]; \
   [v0][0:a][v1][1:a]concat=n=2:v=1:a=1[vout][aout]" \
  -map "[vout]" -map "[aout]" -c:v libx264 -crf 18 -c:a aac -b:a 192k merged.mp4
```

### 3. Crossfade Transition (`xfade`)
```bash
ffmpeg -y -i a.mp4 -i b.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=0.5:offset=4.5[v]; \
   [0:a][1:a]acrossfade=d=0.5[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac out.mp4
```

### 4. MoviePy 2.x Note
If using MoviePy for custom Python/NumPy frame effects, use **MoviePy 2.x** imports (`from moviepy import VideoFileClip, concatenate_videoclips`) and immutable `.with_*()` methods.
