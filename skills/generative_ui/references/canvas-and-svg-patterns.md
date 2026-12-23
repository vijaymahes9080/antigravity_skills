# High-DPI Canvas, Theme Sync & Inline SVG Patterns

## 1. Crisp HiDPI `<canvas>` & ResizeObserver Pattern

A bare `<canvas width="600" height="300">` looks blurry on 2x/3x Retina displays and clips on mobile panes. Always scale the backing store by `window.devicePixelRatio` and read live CSS colors via `getComputedStyle(document.documentElement)`:

```js
function setupCanvas(canvas, drawFn) {
  const ctx = canvas.getContext('2d');
  const readTokens = () => {
    const s = getComputedStyle(document.documentElement);
    return {
      fg: s.getPropertyValue('--foreground').trim() || '#e5e7eb',
      muted: s.getPropertyValue('--muted-foreground').trim() || '#9ca3af',
      border: s.getPropertyValue('--border').trim() || '#374151',
      primary: s.getPropertyValue('--primary').trim() || '#3b82f6',
      isLight: document.documentElement.classList.contains('light'),
    };
  };

  const render = () => {
    const rect = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 3);
    canvas.width = Math.max(1, Math.floor(rect.width * dpr));
    canvas.height = Math.max(1, Math.floor(rect.height * dpr));
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    drawFn(ctx, rect.width, rect.height, readTokens());
  };

  const ro = new ResizeObserver(() => requestAnimationFrame(render));
  ro.observe(canvas);
  const mo = new MutationObserver(() => requestAnimationFrame(render));
  mo.observe(document.documentElement, { attributes: true, attributeFilter: ['class', 'style'] });
  render();
}
```

## 2. Clean Inline SVG Architecture

- **Explicit `viewBox` + Responsive Width**: Declare `viewBox="0 0 W H"` with `class="w-full h-auto"` so diagrams scale cleanly at any iframe width without horizontal scrollbars.
- **Semantic CSS Variables in SVG**: Use `stroke="var(--border)"`, `fill="var(--card)"`, and `fill="var(--foreground)"` directly inside SVG attributes so light/dark host toggles recolor diagrams instantaneously with zero JS redraw.
- **Interactive Tooltips Without Clipping**: Position floating readout cards inside container bounds (clamp `x`/`y` against viewport edges) rather than overflowing the iframe boundary.

## 3. Inline vs. Artifact-Only Placement Heuristic

- **Inline `<agent-embed src="file:///.../widget.html"></agent-embed>`**: Compact (`<= 480px` height), single-focus interactive explainer (e.g., token-bucket rate limiter slider, Big-O curve comparator, Flexbox playground) using `<body class="bg-transparent ...">`.
- **Standalone Artifact Only**: Multi-tab dashboards, deep architecture explorers, or physics canvases needing `>= 500px` height, using `<body class="bg-[var(--background)] ...">`.
