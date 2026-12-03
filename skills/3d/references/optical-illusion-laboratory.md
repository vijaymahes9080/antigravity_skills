# Optical Illusion Laboratory

## Mandatory 6-Step Illusion Protocol

For every optical illusion, always execute and document:
1. **Visual Principle** — Explain the perceptual or geometric mechanism (projection, occlusion, parallax, depth inversion, interference).
2. **Camera & Geometry Contract** — Define exact sweet-spot camera position, FOV, near/far planes, and orthographic vs. perspective requirement.
3. **Rendering Technique** — Specify shader, stencil/portal buffer, raycast projection, or custom depth handling.
4. **Implementation** — Build the geometry/shader cleanly.
5. **Multi-Angle Verification** — Inspect from both the **sweet-spot angle** (illusion intact) and **off-axis angles** (revealing the true 3D construction).
6. **Limitations** — Document viewing-cone tolerance, projection distortion, or shadow/lighting constraints. Never claim a static perspective trick is a physically valid impossible object.

---

## Illusion Archetypes & Implementation Strategies

### A. Perspective Illusions (Anamorphic & Forced Perspective)
- **Anamorphic Projection**:
  - Cast rays from the **sweet-spot camera** through a 2D image/target plane onto arbitrary 3D scene geometry (walls, pillars, floor).
  - Either bake UV coordinates via projective texturing in a vertex/fragment shader (`projMatrix * viewMatrix * modelMatrix * vec4(position, 1.0)`) or deform vertices along camera rays (`pos = camPos + normalize(rayDir) * targetDepth`).
  - **Interactive Hook**: Provide a "Snap to Sweet Spot" button + free OrbitControls so users can experience the reveal when orbiting away.
- **Forced Perspective**:
  - Scale objects proportionally to their distance from the sweet-spot camera (`scale = distance / referenceDistance`) so distant huge objects match near small objects in screen space.

### B. Impossible Geometry (Penrose Triangle, Impossible Stairs, Escher)
- **True Construction**: Use **orthographic camera** (or very narrow FOV perspective) aligned to an isometric angle (e.g., `azimuth = 45°`, `elevation = 35.264°`) combined with **depth-buffer / stencil occlusion** or split geometry segments that only align from the target view.
- **Interactive Escher**: Use render-to-texture portals or stencil buffers so different staircases obey different local gravity vectors.

### C. Spatial Illusions (Infinite Corridors, Mirror Rooms, Portals)
- **Portals**: Render the destination camera's view into a `WebGLRenderTarget` (aligned via virtual camera transform relative to portal plane) and sample it in screen space (`gl_FragCoord.xy / uResolution`) on the portal mesh.
- **Infinite Mirror Room**: Use recursive render targets (capped at 3–5 bounces for performance) or analytical raymarching inside a bounding box (`mod(p, cellSize)`).

### D. Optical Effects (Moiré, Holographic, Chromatic, Depth Inversion)
- **Moiré Interference**: Layer two high-frequency procedural grids/gratings with slight angular or scale offset; animate phase/rotation via pointer position.
- **Hollow-Face / Depth Inversion**: Invert normals or modulate lighting direction relative to camera to flip perceived concavity/convexity.
