# Immersive Web Experiences & Interaction Contracts

## 1. Mandatory Interaction Contract

Every interactive 3D element must implement all 5 steps:

```text
INPUT (pointer, touch, keyboard, scroll, UI)
  -> EVENT (raycast hit, keydown, ScrollTrigger progress)
  -> STATE CHANGE (Zustand / store update)
  -> SCENE UPDATE (material, transform, camera preset, animation)
  -> USER FEEDBACK (cursor change, highlight/outline, HUD readout, ARIA announcement)
```

**Zero Dead Controls**: If an object appears clickable (glow, button, hotspot, lever), it must trigger a real state change and feedback.

---

## 2. Core Interaction Patterns

### Raycasting & Hover/Click
- In R3F, attach `onPointerOver`, `onPointerOut`, and `onClick` only to interactive meshes (call `e.stopPropagation()` on `onClick` / `onPointerOver` to prevent hitting occluded objects behind).
- Toggle `document.body.style.cursor = 'pointer'` on hover and reset on pointer out/unmount.
- Distinguish a **drag** from a **click** (ignore `onClick` if pointer moved > 5px between `pointerdown` and `pointerup` while orbiting).

### Scroll-Controlled 3D (Scrollytelling)
- Keep the `<Canvas>` `position: fixed; inset: 0; pointer-events: none` (or selective `pointer-events` on interactive overlays) behind semantic scrollable HTML `<section>`s.
- Drive camera/object keyframes from normalized scroll progress `0..1` via GSAP `ScrollTrigger` or `@react-three/drei` `<ScrollControls>`, ensuring HTML content remains selectable and screen-reader accessible.

### Required UI States
1. **Loading**: Progress bar or skeleton with percentage/status (never a blank screen).
2. **Empty**: Clear guidance if user-uploaded/filtered 3D data has 0 items.
3. **Error / Context Lost**: Human-readable message + "Reload 3D View" button + static fallback image.
4. **Fallback**: 2D high-res render or interactive gallery when WebGL/WebGPU is unavailable.
