---
name: remotion-motion-graphics
description: >-
  Programmatic motion graphics using Remotion (React/TypeScript) and
  HyperFrames (HTML/CSS/GSAP), including kinetic typography, data
  visualization, and 2D animation. Lead agent: Motion Graphics Agent.
---

# Motion Graphics & Animation (Remotion & HyperFrames)

## Covered Capabilities
- Remotion React Animation (`useCurrentFrame`, `spring`, `interpolate`, `<Sequence>`)
- HTML/CSS/GSAP Animation (HyperFrames `gsap.timeline({ paused: true })`)
- Typography Animation & Kinetic Typography
- Data Visualization (animated charts, counters, progress bars) & 2D Animation

## Engine Selection
- **Use Remotion** for componentized React/TS explainers, SaaS UI demos, data-driven templates, and caption overlays.
- **Use HyperFrames** (`heygen-com/hyperframes`) for standalone HTML/CSS/GSAP motion scenes.
- **Fallback (no Node/Chromium):** Use FFmpeg `drawtext` / `overlay` / `zoompan` or MoviePy `TextClip`.

## Remotion Render Checklist
1. Ensure `Root.tsx` registers `<Composition>` with exact `width`, `height`, `fps`, and `durationInFrames = Math.round(duration_sec * fps)` from `project-manifest.json`.
2. Never use wall-clock timers or unseeded `Math.random()`.
3. Render deterministically: `npx remotion render <Entry> <CompId> <out.mp4> --codec=h264`.
4. Validate output via `../../scripts/render_validator.py`. See `../../references/motion-design.md`.
