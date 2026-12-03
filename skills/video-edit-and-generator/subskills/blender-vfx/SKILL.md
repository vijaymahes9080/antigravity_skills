---
name: blender-vfx
description: >-
  Headless Blender 3D animation, product turntables, camera flythroughs,
  motion tracking, and Blender Compositor VFX via --background --python.
  Lead agent: Cinematography & VFX Agent.
---

# Blender 3D Animation & VFX

## Covered Capabilities
- 3D Animation (keyframed meshes, cameras, lighting, Cycles/EEVEE)
- Blender VFX (compositor nodes, glare/bloom, 3D camera projection)

## Pre-Flight Check
Verify `blender` is `INSTALLED_VERIFIED` via `env_check.py`. If Blender is missing, do not fabricate 3D renders; report unavailability or route to Remotion Three.js (`@remotion/three`) if Node+Chromium are present.

## Headless Execution Pattern
```bash
blender --background --python render_scene.py -- --output //renders/scn001_ --frames 1..150
```
- Always set `scene.render.fps`, `scene.render.resolution_x`, `scene.render.resolution_y`, and `scene.render.filepath` from `project-manifest.json`.
- Render image sequences (PNG/EXR) for long scenes so interrupted renders can resume, then encode with FFmpeg (`-framerate 30 -i frame_%04d.png`).
