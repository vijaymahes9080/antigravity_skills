---
name: generative_ui
description: How to render rich self-contained interactive HTML/SVG/Canvas widgets inline in chat (<agent-embed>) or as standalone Antigravity artifacts. Use for live diagrams, interactive data visualizations, parameter sliders, algorithm walkthroughs, and explorable explanations beyond static markdown.
---

# Master Generative UI & Interactive Artifact Engineering

## 1. Role, Mental Model & Scope
- **Domain**: Explorable Explanations, CSP-Safe Interactive Artifacts & In-Chat Data Visualization
- **Veteran Mental Model — The One-Screen Explorable Toy**: Static diagrams explain *one* frozen snapshot; great generative UI lets the user **turn 2–3 high-signal levers** (sliders, steppers, toggles) and watch math, state machines, or architecture flows respond live with synchronized numeric readouts. Keep the control surface compact so the artifact teaches at a glance instead of turning into a 20-knob cockpit.
- **Explicit Exclusions**:
  - Simple tables or 3-bullet summaries where plain Markdown is faster to scan.
  - Editing the user's application codebase -> route via `/automatic-choose-skills` to `frontend-craft-design-engineering`, `react-nextjs-pro`, or `frontend-shadcn-component-library`.
  - WebGL/3D worlds or static raster renders -> route to `3d` or `image-generate`.

## 2. Sandbox, CSP & Host Theme Architecture

1. **Write Self-Contained Artifact**:
   - Save a single `.html` file in the artifact directory via `write_file` with `ArtifactMetadata: { UserFacing: true, RequestFeedback: false, Summary: "..." }`.
   - Load **only** the allowlisted Tailwind script—all external CDNs (`unpkg`, `jsdelivr`, `cdnjs`, Google Fonts, external Chart.js/D3/Three.js) are blocked by sandbox CSP:
     ```html
     <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
     ```
2. **Respect Host Semantic Tokens (Never Override `:root`)**:
   - The host iframe injects `--background`, `--content`, `--card`, `--sidebar`, `--border`, `--foreground`, `--muted-foreground`, `--placeholder`, `--primary`, `--primary-foreground`, `--secondary`, `--secondary-foreground`, and `--accent`.
   - Never declare fallback values on `:root` and never hardcode `bg-slate-900` or `text-white`. Always paint with `bg-[var(--card)]`, `text-[var(--foreground)]`, `text-[var(--muted-foreground)]`, and `border-[var(--border)]`. See [sandbox-and-theming.md](./references/sandbox-and-theming.md).
3. **Inline Embed vs. Standalone Artifact**:
   - **Compact (`< 500px` tall)** explaining the surrounding text: `<body class="bg-transparent text-[var(--foreground)] antialiased p-4">` with a `bg-[var(--card)]` shell, embedded via `<agent-embed src="file:///<artifact_path>/widget.html"></agent-embed>`.
   - **Full Dashboard / Simulation (`>= 500px`)**: artifact-only (no inline embed) with `<body class="bg-[var(--background)] ...">`.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
</head>
<body class="bg-transparent text-[var(--foreground)] antialiased p-4">
  <section class="bg-[var(--card)] border border-[var(--border)] rounded-xl p-5 shadow-sm">
    <header class="flex items-baseline justify-between gap-4 mb-4">
      <h2 class="text-base font-semibold text-[var(--foreground)]">Interactive Model</h2>
      <output id="metric" class="text-xs font-mono text-[var(--muted-foreground)] tabular-nums">0 ms</output>
    </header>
    <!-- Self-contained SVG/Canvas + 2-3 high-signal controls -->
  </section>
</body>
</html>
```

## 3. HiDPI Canvas, Inline SVG & Zero-Dead-Widget Standards
- **HiDPI Canvas Scaling**: Multiply backing store dimensions by `Math.min(window.devicePixelRatio || 1, 3)` inside a `ResizeObserver`, and watch `document.documentElement` class/style mutations with `MutationObserver` so toggling host Light/Dark mode redraws `<canvas>` strokes immediately. Pattern in [canvas-and-svg-patterns.md](./references/canvas-and-svg-patterns.md).
- **SVG Theme Binding**: Prefer `stroke="var(--border)"` and `fill="var(--foreground)"` directly in inline SVG attributes so theme polarity switches automatically with zero JS overhead.
- **Accuracy First**: Every slider, scrubber, or preset pill must drive real underlying formulas/state transitions (`tabular-nums` on live readouts; `prefers-reduced-motion` respected on loops).

## 4. Production Failure Modes (Veteran Field Notes)
- **The CSP Blank-Chart Crash**: Importing Chart.js or D3 from `jsdelivr` works in a local browser tab and dies silently inside the sandboxed artifact iframe. Build crisp inline `<svg>` polylines, bar charts, or `<canvas>` renderers directly in vanilla JS.
- **DOM-String XSS in Dynamic Diagrams**: Concatenating user-supplied labels into ``svg.innerHTML = `<text>${label}</text>` `` breaks markup on `<` / `&` and creates injection bugs. Use `document.createElementNS` + `.textContent` for every dynamic node.
- **Iframe Horizontal Overflow & Clipped Tooltips**: Hardcoded `width="800"` on `<svg>` or un-clamped hover tooltips near the right edge forces horizontal scrollbars inside inline chat embeds. Always use `viewBox="0 0 800 360"` + `class="w-full h-auto"` and clamp tooltip coordinates inside container bounds.

## 5. Verification Gates
Before returning any widget to the user, verify:
1. Zero external URLs other than `https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js`.
2. Zero `:root` custom-property overrides and zero hardcoded dark/light hexes (`#fff`, `#000`, `bg-slate-900`, `text-white`) on structural surfaces.
3. Every visible control updates DOM/SVG/Canvas state smoothly with keyboard reachability (`Tab`, `Arrow*`, `Enter`/`Space`) and zero console errors.

## 6. Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me`**: Before building a complex multi-tab visualization, ask one clarifying question (with a default): inline `<agent-embed>` explainer (`< 500px`) vs full-pane interactive explorer, and the 2–3 parameters the user cares most about manipulating.
- **`/learn`**: Extract reusable vanilla SVG/Canvas micro-renderers (e.g., HiDPI `ResizeObserver` + `MutationObserver` wrapper, clamped hover tooltip helper) and CSP gotchas into `learning_proposal.md`.
- **`/boost`**: Escalate when authoring complex physics steppers, interactive DAG/tree auto-layouts, or real-time audio/FFT canvas visualizers without third-party chart libraries.
- **`/automatic-choose-skills`**: Hand off to `3d` for WebGL/Three.js spatial scenes, `image-generate` for static raster illustrations, `web-accessibility-wcag` for complex keyboard/ARIA widget auditing, and `document-maker` when the user needs an exportable PDF/PPTX/DOCX deck instead of an ephemeral chat widget.

## 7. Reference Library
- [Sandbox CSP & Host Theme Contract](./references/sandbox-and-theming.md) — Allowlisted scripts, semantic CSS variables, and XSS-safe DOM creation.
- [HiDPI Canvas & Inline SVG Patterns](./references/canvas-and-svg-patterns.md) — `devicePixelRatio` scaling, `MutationObserver` light/dark sync, and embed sizing rules.
