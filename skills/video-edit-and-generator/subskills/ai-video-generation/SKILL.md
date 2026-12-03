---
name: ai-video-generation
description: >-
  Text-to-Video, Image-to-Video, Reference-to-Video, AI B-roll generation,
  character consistency, scene extension, video restyling, and AI enhancement.
  Lead agent: AI Generation Agent.
---

# AI Video Generation

## Covered Capabilities
- Text-to-Video (T2V), Image-to-Video (I2V), Reference-to-Video (R2V)
- AI B-Roll Generation & Video Restyling
- Character Consistency & Scene Extension
- AI Video Enhancement

## Mandatory Pre-Flight Gate
1. Run `python ../../scripts/env_check.py --json`.
2. Verify **either**:
   - Local ComfyUI (`127.0.0.1:8188`) + ≥ 8 GB VRAM GPU, **OR**
   - An explicitly configured cloud provider API key in the user's environment.
3. **If neither is available:** Do not fabricate outputs. Fall back to procedural motion graphics (`remotion-motion-graphics` / `ffmpeg-processing`) or user-supplied media, and document the hardware/API limitation.

## Consistency & Extension Protocol
- **Character Consistency:** Generate a reference keyframe first, lock `seed` and character anchor descriptors in `project-manifest.json`, then drive shots via I2V.
- **Scene Extension:** Extract the last clean frame (`ffmpeg -sseof -0.1 -i clip.mp4 -frames:v 1 last.png`) as the I2V input for the next shot.
- See `../../references/generation-workflows.md` for Wan 2.1, LTX-Video, and AnimateDiff guidelines.
