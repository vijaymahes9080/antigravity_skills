# Motion Design Engineering (Remotion & HyperFrames/GSAP)

## 1. Remotion (React + TypeScript) Best Practices

- **Deterministic Frame Math:** Drive all animations from `useCurrentFrame()` and `useVideoConfig()` (`fps`, `width`, `height`, `durationInFrames`). Never use `Date.now()`, `Math.random()` (use `random(seed)`), or CSS `@keyframes` transitions that ignore frame-seeking.
- **Physics & Easing:**
  - Use `spring({ frame, fps, config: { damping: 200, stiffness: 120 } })` for crisp, non-bouncy UI entrances.
  - Use `interpolate(frame, [start, end], [from, to], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.22, 1, 0.36, 1) })` for controlled motion.
- **Sequence & Audio Sync:** Wrap each scene in `<Sequence from={startFrame} durationInFrames={lenFrames}>` matching `project-manifest.json`. Use `<Audio>` / `<Html5Audio>` for narration and music.
- **Official Skills:** If working in a Remotion project, `npx remotion skills add` provides up-to-date Remotion API rules.

## 2. HyperFrames (HTML / CSS / GSAP) Best Practices

- Use **HyperFrames** (`heygen-com/hyperframes`, Apache 2.0) when authoring standalone HTML/CSS/GSAP animations without React.
- Build timelines with `const tl = gsap.timeline({ paused: true })` so the headless Chromium renderer can deterministically seek every frame.
- Run `npx hyperframes check` before rendering to catch layout overflows or missing assets.

## 3. Kinetic Typography & Data Visualization Rules

- **Hierarchy:** Max 2 font families per project (e.g., bold geometric display + clean sans/mono).
- **Readability:** Minimum `48px` body / `72–120px` headline at `1080p`. Contrast ratio `≥ 4.5:1` (use subtle dark scrims `rgba(0,0,0,0.45)` behind text over video).
- **Pacing:** Hold static readable text at least `0.3s` per word + `0.5s` buffer. Stagger list items by `4–6 frames` at `30 fps`.
