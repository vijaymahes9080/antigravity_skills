# Core Web Vitals & Modern Layout Failure Modes

Production UI audits regularly miss layout and rendering defects that only surface on mid-tier mobile devices, slow networks, or dynamic locale data.

## 1. Cumulative Layout Shift (CLS <= 0.1) Traps

| Failure Mode | Symptom | Root Cause | Deterministic Fix |
|---|---|---|---|
| **Font-swap reflow** | Heading jumps 1–3 lines ~400ms after first paint | Fallback system font has different x-height/advance width than webfont (`font-display: swap`) | Add `@font-face` metric overrides (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`) or Next.js `next/font` auto-metrics |
| **Unsized media & embeds** | Feed shifts downward as images/iframes decode | Missing intrinsic `width`/`height` attributes or CSS `aspect-ratio` | Declare `aspect-ratio` on wrapper + `width`/`height` on `<img>`; reserve fixed-height slot for async charts/embeds |
| **Late-injected banners** | Cookie consent or promo bar pushes hero CTA under cursor | Prepended DOM node in normal flow above existing content | Reserve banner space at bottom (`position: fixed`) or top (`min-height` placeholder) and animate via `transform` only |
| **Scroll-bar gutter pop** | Page shifts 15px horizontally when modal opens or list expands | `overflow-y: auto` triggers scrollbar appearance on Windows/Linux | Apply `scrollbar-gutter: stable` on `html` or scroll container |

## 2. Interaction to Next Paint (INP <= 200ms)

- **Long-Task Hydration Freeze**: Hydrating a 2,000-row table or heavy chart on mount blocks input frames for >300ms. Split with React `<Suspense>`, virtualized lists (`@tanstack/react-virtual`), or yield back to the browser main thread:
  ```ts
  async function yieldToMain(): Promise<void> {
    if ('scheduler' in globalThis && typeof (globalThis as any).scheduler?.yield === 'function') {
      return (globalThis as any).scheduler.yield();
    }
    return new Promise((resolve) => setTimeout(resolve, 0));
  }
  ```
- **Unthrottled Resize/Scroll Listeners**: Never mutate layout-reading properties (`offsetHeight`, `getBoundingClientRect()`) inside `scroll` handlers (causes forced synchronous layout / layout thrashing). Use `IntersectionObserver`, `ResizeObserver`, or CSS `scroll-timeline` instead.
- **Input Delay from Optimistic Mutation Blindness**: Button click appears frozen during `await fetch(...)`. Wrap non-urgent tree updates in `startTransition` and apply immediate `aria-busy` / pending state on the trigger.

## 3. Modern CSS Baseline Hazards (2026+)

- **`100vh` Mobile Viewport Clip**: Safari/Chrome mobile toolbars eat the bottom of `100vh` containers, hiding primary submit buttons. Use `min-h-dvh` (`100dvh`) for full-viewport shells and `100svh` for hero heights that must stay stable during scroll.
- **`overflow: hidden` Killing Sticky & Focus Rings**: Any ancestor with `overflow: hidden` silently breaks `position: sticky` and clips `:focus-visible` outlines (`outline-offset`). Replace with `overflow: clip` where clipping is strictly visual.
- **Container Queries vs Viewport Breakpoints**: Reusable cards placed in both a 3-column grid and a 280px sidebar break if styled with `@media (min-width: 768px)`. Use CSS `@container` (`container-type: inline-size`) so components adapt to their actual parent width.
- **Stacking Context Leakage**: `transform`, `opacity < 1`, `filter`, or `isolation: isolate` creates a new stacking context—causing tooltips or dropdowns with `z-index: 9999` to render *behind* sibling cards. Use native `<dialog>`, Popover API (`popover="auto"`), or CSS Anchor Positioning (`position-anchor` / `position-try-fallbacks`) for top-layer overlays.
- **iOS Input Auto-Zoom**: `<input>` with computed `font-size < 16px` forces Safari on iOS to zoom the viewport on focus. Keep form control text `>= 16px` on touch viewports.
