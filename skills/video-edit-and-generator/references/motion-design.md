# Motion Design & Real-Time Editor Engineering (Remotion, HyperFrames & VN MCP)

## 1. Real-Time Video Editor Standards (All Engines)

Apply these professional NLE craft standards across Remotion, HyperFrames, FFmpeg, and VN projects:

- **Beat-Synced Cut Cadence:** For Instagram Reels, TikToks, and promo teasers, keep average shot length `<= 2.5s` (`0.6s–2.5s` typical). Cut on audio transients/beat markers (`<= 0.15s` delta) and insert short `0.5s–1.6s` dramatic blackout/riser beats instead of 4–15s static holds.
- **Continuous Intra-Shot Motion (100% of Shots):** Every shot must carry active visual motion (slow camera push/pull zoom, directional pan, rising embers/particles, optical light sweep, or kinetic text entrance). Zero frozen slideshows (`render_validator.py` Check 16 requires `>= 15%` active intervals `MAD >= 1.5`; target `50%+` for high-energy teasers).
- **Multi-Layer & Two-Tone Typography:**
  - Pair contrasting font styles (bold display/grunge + serif or clean geometric sans; max 2–3 families).
  - Use two-tone color splits (`#FFFFFF` + brand gold/crimson), subtle low-opacity ghost background type (`opacity 0.12–0.18`), and paired `shadowColor` + `shadowBlur` (`8–15`) or dark scrims (`opacity 0.45–0.72`).
  - **Zero Horizontal Clipping:** Enforce explicit `\n` line breaks (`<= 12` chars/line at headline sizes `fontSize >= 36`) and keep all glyphs inside `x ∈ [0.06, 0.94]` (`6–8%` side margins) and `y ∈ [0.14, 0.80]` on `9:16` vertical canvases.
- **Repurposing Existing Brand & Poster Assets:** When limited to static posters/logos, extract distinct event badges, dates, and emblems via crop rects (`fit: "fit"`) framed inside rounded masks (with `border.width=0` or a separate rounded backing pill behind them) rather than repeating bare background dots.

---

## 2. VN MCP Real-Time Editor Constraints & Tool Sequencing

When editing via the VN MCP server, strictly enforce these verified engine constraints:

1. **No `set_keyframes` on Main-Track Images:** Applying `set_keyframes` directly to main-track `image` clips causes VN to tag `unsupportedEffects=["keyframes"]` and render the clip frozen. Instead, animate main-track images via:
   - `set_clip_zoom` (`zoom-in`, `zoom-out`, `move-up`, `move-down`, `move-left`, `move-right`) on every main-track image clip.
   - `set_clip_fx` (check `get_resource` `minSec`/`maxSec` before applying to short `<= 2.0s` clips so `durationSec` is never `out_of_range`).
   - `set_clip_appearance` (`adjust`, `filter`, `blur`) and kinetic `set_transition` (`zoom-blur`, `rotate-zoom`, `glitch`, `fade-black`, `blink`).
2. **Mandatory Overlay Call Order:**
   `add_overlay` (top-left `frame` `{x, y, width, height}`) -> `set_clip_appearance` (`border`, `blendMode`, `adjust`) -> `set_mask` (optional) -> `set_animation` **OR** `set_keyframes`.
   - `add_overlay` does **not** accept `border` or `blendMode`; set them in `set_clip_appearance`.
   - **Rounded Mask + Square Border Trap:** In VN, `set_clip_appearance(border=...)` draws a sharp square border *outside* `set_mask(shape="rectangle", cornerRadius>0)`, leaving dark corner gaps. Set `border.width=0` on masked cards (or place a separate rounded backing pill behind them).
   - Never call `set_clip_appearance` or `set_mask` after `set_keyframes` (rejected with `keyframed`).
   - Never combine `set_mask` with `x`/`y`/`scale` keyframes (`not_available`: use `set_animation` `in/*` on masked overlays).
3. **Text Animation & Font Rules:**
   - Never use `scale` keyframes on text (`not_available`); animate text scale/pop via `set_animation` (`textAnimation`: `popping-word-by-word`, `popping-lines`, `word-slide-up`; or `in`: `scale-up`, `slide-from-left`, `slide-from-right`) and reserve `set_keyframes` on text for `opacity`, `x`, `y`, `rotation`, or color/shadow properties.
   - Always pair `shadowColor` with an explicit `shadowBlur` (`8–15`).
   - Import local fonts via `import_fonts` and use the **exact PostScript `font` names** returned (avoid `(not downloaded)` cloud weights).
4. **Panning `screen` Atmosphere Overlays:** Keep `scale >= 1.35` and bound center `y ∈ [0.42, 0.58]` (`|dy| <= (scale - 1) / 2`) so overlay edges never reveal hard borders inside the viewport.
5. **Cover Flash Trap (`set_cover`):** Calling `set_cover(path=...)` with a custom still photo prepends 2 frames (`~67ms` at 30fps) of that cover image at `t=0.0s` of the exported MP4. Leave `set_cover` automatic (call with no `path`/`atSec`) unless an explicit opening cover frame is intended, and always inspect frames `0–2` of the export.
6. **Pre-Export Check (`unsupportedEffects` & Visual Proof):**
   - Run `get_project` and confirm `unsupportedEffects` is empty (`[]` or absent) on **all main-track clips** (`main` items—nonzero entries on main-track items freeze playback).
   - VN's partial MCP reader tags `overlay` `set_animation` and `overlay`/`text` `set_keyframes` with `unsupportedEffects=["animation"]` / `["keyframes"]` metadata even though VN renders them properly on export; on those overlay/text items, verify visually via `preview_frames` and the exported contact sheet that the animations and keyframes actually render across frames.

---

## 3. Remotion (React + TypeScript) Best Practices

- **Deterministic Frame Math:** Drive all animations from `useCurrentFrame()` and `useVideoConfig()` (`fps`, `width`, `height`, `durationInFrames`). Never use `Date.now()`, `Math.random()` (use `random(seed)`), or CSS `@keyframes` transitions that ignore frame-seeking.
- **Physics & Easing:**
  - Use `spring({ frame, fps, config: { damping: 200, stiffness: 120 } })` for crisp, non-bouncy UI entrances.
  - Use `interpolate(frame, [start, end], [from, to], { extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.22, 1, 0.36, 1) })` for controlled motion.
- **Sequence & Audio Sync:** Wrap each scene in `<Sequence from={startFrame} durationInFrames={lenFrames}>` matching `project-manifest.json`. Use `<Audio>` / `<Html5Audio>` for narration and music.
- **Official Skills:** If working in a Remotion project, `npx remotion skills add` provides up-to-date Remotion API rules.

## 4. HyperFrames (HTML / CSS / GSAP) Best Practices

- Use **HyperFrames** (`heygen-com/hyperframes`, Apache 2.0) when authoring standalone HTML/CSS/GSAP animations without React.
- Build timelines with `const tl = gsap.timeline({ paused: true })` so the headless Chromium renderer can deterministically seek every frame.
- Run `npx hyperframes check` before rendering to catch layout overflows or missing assets.

## 5. Kinetic Typography & Data Visualization Rules

- **Hierarchy:** Max 2–3 font families per project (e.g., bold geometric display + serif/clean sans/mono).
- **Readability:** Minimum `48px` body / `72–120px` headline at `1080p` (`16:9`), or safe-wrapped `fontSize <= 54` (`<= 12` chars/line) at `1080x1920` (`9:16`). Contrast ratio `≥ 4.5:1` (use subtle dark scrims `rgba(0,0,0,0.45–0.72)` behind text over video).
- **Pacing:** Hold static readable text at least `0.3s` per word + `0.5s` buffer while keeping background/camera/particle motion active. Stagger list items by `4–6 frames` at `30 fps`.

---

## 6. VN-Design Pro-Max Editable Workflow (Extracted from `cawcut/vn-design`)

When building or editing editable VN projects alongside the `vn-design` skill (`C:\Users\vijay\.gemini\config\skills\vn-design\SKILL.md`):

- **VN-First, SVG-Second Rule:** Build every word (`add_text`), caption (`import_srt` / `generate_captions_in_project`), flat background (`add_clips`), panel/bar (`add_overlay` + `color`), solid shape (`add_sticker` kind `shape`), and motion (`set_animation` / `set_keyframes`) using VN's native items so the user can retype, recolor, and retime directly on the timeline. Use SVG only with an explicit `data-vn-reason`:
  - `undrawable` (gradients/glows inside shapes, particles, morphing paths, line charts, jointed figures)
  - `steps` (>15 tool calls or many static overlay layers that clutter the timeline)
  - `per-frame` (self-drawing paths, traced shapes)
  - `group` (coupled multi-part figures/diagrams)
  - Always audit SVGs with `node <vn-design>/scripts/vn-design.mjs svg audit <file>` before adding.
- **3-Checkpoint Collaboration & Revision Safety:**
  - Pause at: **(1) Rough Cut**, **(2) Styling**, **(3) Pre-Export** with `preview_frames(maxSize=480)` (or `layout="sheet"` for multi-frame overview / `reference` side-by-side).
  - Always call `get_project_changes` with the last revision you received before resuming after a pause, and never overwrite user edits.
- **Work Folder Memory & Evidence Discipline:**
  - Maintain `BRIEF.md` and `PROGRESS.md` (plus `TIMELINE.md` / `ELEMENTS.md` for remakes and style packs) outside any pack folder.
  - Tag every claim as `measured` (tool output), `seen` (inspected frame), or `inferred` (deduced).
- **8 Production Modes:** `create` (from idea), `produce` (from style pack), `refine` (edit existing project), `slice` (long video -> shorts), `explain` (script + voice/pages), `recreate` (1:1 remake with `compare video --retime`), `make-pack` (save reusable style pack), `effects-packs`.
- **Credit & Upload Guardrails:** Check `get_workspace` (`pro`, `signedIn`) first. Quote credit-spending calls without `maxCredits` before asking the user to approve; retry with `maxCredits` only after explicit approval. Never fake unsupported effects.
