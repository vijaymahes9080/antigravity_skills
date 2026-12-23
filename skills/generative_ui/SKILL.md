---
name: generative_ui
description: How to render rich interactive HTML widgets inline in the chat or as standalone artifacts. Use this skill when you want to show the user diagrams, data visualizations, interactive controls, educational walkthroughs, or any rich visual content beyond plain text and markdown.
---

# Master Generative UI & Interactive Artifact Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Interactive Visualization & In-Chat UI Engineering
- **Target Roles**: Frontend Engineer, Data Visualization Engineer, Technical Educator
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Interactive diagrams, data visualizations, sliders/controls, educational walkthroughs, dashboards, or rich visual artifacts beyond plain markdown.
- **Explicit Exclusions**:
  - Simple one-off text answers or short tables where markdown suffices.
  - Editing the user's application source code (use `react-nextjs-pro` / `frontend-craft-design-engineering` instead).

## 3. Real-Time Execution & Research Workflow
1. **Create the Self-Contained HTML Artifact**:
   - Write a single `.html` file to the artifact directory using `write_file` with `ArtifactMetadata: { UserFacing: true, RequestFeedback: false, Summary: "..." }`.
   - Include ONLY the allowlisted gstatic Tailwind script (all other external CDNs are blocked by CSP):
     ```html
     <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
     ```
2. **Use Host Semantic Theme Variables**:
   - Never declare local fallbacks on `:root`; the host iframe injects `--background`, `--content`, `--card`, `--sidebar`, `--border`, `--foreground`, `--muted-foreground`, `--placeholder`, `--primary`, `--primary-foreground`, `--secondary`, `--secondary-foreground`, and `--accent`.
   - Use `bg-[var(--card)]`, `text-[var(--foreground)]`, `text-[var(--muted-foreground)]`, `border-[var(--border)]` instead of hardcoded `bg-slate-900` or `text-white`.
3. **Placement Decision (Artifact-Only vs. Inline Embed)**:
   - **Default to artifact-only** for large dashboards, simulations, or multi-panel apps.
   - **Embed inline** with `<agent-embed src="file:///<artifact_path>/widget.html"></agent-embed>` when compact (`< 500px` tall) and directly illustrating the surrounding explanation.

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
</head>
<body class="bg-transparent text-[var(--foreground)] antialiased p-5">
  <div class="bg-[var(--card)] text-[var(--foreground)] border border-[var(--border)] rounded-xl p-5 shadow-sm">
    <h2 class="text-[var(--foreground)] font-semibold text-lg">Title</h2>
    <p class="text-[var(--muted-foreground)] text-sm">Description</p>
    <!-- Interactive content -->
  </div>
</body>
</html>
```

## 4. Efficiency, Effectiveness & Creativity
- **Inline vs. Standalone Backgrounds**: Use `bg-transparent` on `<body>` for inline `<agent-embed>` widgets (with a `bg-[var(--card)]` container) and `bg-[var(--background)]` for standalone full-pane dashboards.
- **Canvas Theme Awareness**: For `<canvas>` rendering, check `document.documentElement.classList.contains('light')` to adapt stroke/fill colors.
- **Progressive Disclosure**: Default complex simulations or multi-metric dashboards to 2–3 high-signal controls/tabs rather than overwhelming the viewport with 15 sliders.

## 5. Verification Gates & Quality Standards
- **CSP & Theme Gate**: Confirm zero external CDN URLs other than `tailwindcss.min.js`, zero `:root` overrides, and high contrast in both light and dark host themes.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Loading Chart.js/D3/Three.js from unpkg/jsdelivr (blocked by CSP—write lightweight inline SVG/Canvas or vanilla JS instead).
- **Anti-Pattern**: Hardcoding `text-white` or `bg-slate-900` (breaks light-mode contrast).

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Progressive Interactive Clarity**: Render visuals that *teach and let users manipulate parameters*—live sliders, toggles, state transitions, and diagrams beat walls of prose every time.
- **Theme & Accessibility Native**: Match host dark/light polarity, maintain high contrast, support keyboard controls, and keep layouts responsive without horizontal scroll.
- **Zero Dead Widgets**: Every visible control must update the visualization smoothly and reflect accurate underlying math/data.
