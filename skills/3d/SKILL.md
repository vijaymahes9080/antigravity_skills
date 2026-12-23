---
name: 3d
description: >-
  Pro-Max Autonomous 3D Creative Engineering Intelligence for designing,
  generating, programming, simulating, and deploying production 3D visual
  experiences across Three.js (r17x+ / WebGPURenderer / TSL), WebGL 2, WebGPU,
  React Three Fiber v9 (React 19), 3D Gaussian Splatting (Spark.js / SPZ),
  Blender (Geometry Nodes / bpy / MCP), GLSL/WGSL shaders, Rapier/Jolt physics,
  WebXR/USDZ spatial commerce, optical illusions, procedural geometry, AI 3D
  asset pipelines (TRELLIS, Hunyuan3D, Tripo, Meshy, Rodin, Google Flow), and
  high-craft interactive 3D portfolios. Use when creating 3D artwork/renders,
  interactive 3D websites/portfolios/configurators, optical illusions,
  Gaussian splat scenes, procedural environments, custom shaders, or 3D data
  visualizations.
---

# Master 3D Creative Engineering Studio (Pro Max Edition)

## 1. Intended Role & Domain
- **Primary Domain**: Real-Time 3D Graphics, WebGPU/TSL, 3D Gaussian Splatting, Shaders, Physics, Spatial Web (WebXR/USDZ), Procedural Geometry, AI 3D Pipelines & Interactive 3D Portfolios
- **Target Roles**: Principal 3D Architect, R3F v9 / Three.js Engineer, TSL/WGSL/GLSL Shader Programmer, Blender Technical Artist, Creative Director
- **Architectural Layer**: Layer 2 (Specialized Creative, Spatial & Interactive 3D Engineering)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "3d", "three.js", "react three fiber", "r3f", "webgl", "webgpu", "tsl", "glsl", "wgsl", "gaussian splatting", "3dgs", "spz", "spark.js", "blender", "geometry nodes", "blender mcp", "rapier", "jolt physics", "webxr", "usdz", "model-viewer", "optical illusion", "procedural geometry", "digital twin", "3d portfolio", "isometric diorama".
- **Explicit Exclusions**:
  - Do NOT spin up a Three.js app for a static 2D image render (use Blender or `image-generate`).
  - Do NOT add React/R3F overhead if the host app has no React.
  - Do NOT ship unoptimized raw AI meshes or unbounded `setState` calls inside `useFrame`.

## 3. Pre-Flight Interrogation & Workflow Integration

### `/grill-me` Before Writing Scene Code
Lock these four constraints one question at a time (with sensible defaults) before scaffolding geometry or shaders:
1. **Operating Mode**: Mode A (2D render / `.glb` / `.usdz` asset), Mode B (interactive configurator, twin, splat, or WebXR), or Mode C (hybrid hero + interactive portfolio)?
2. **Renderer & Fallback Floor**: `WebGPURenderer` + TSL with automatic WebGL 2 fallback (default), or strict WebGL 2 / `<model-viewer>`?
3. **Target GPU Tier & VRAM Ceiling**: Desktop-high (`<= 100` draws, `<= 500k` tris, 2K KTX2) vs mobile budget (`<= 40` draws, `<= 150k` tris, `<= 2–4 MB` payload, `<= 1.5M` splats)?
4. **Spatial Commerce / Motion Policy**: Require dual `.glb` + `.usdz` AR Quick Look parity, and how should `prefers-reduced-motion` degrade camera/particle animation?

### `/boost` Escalation Triggers
Escalate into multi-agent deep reasoning when encountering:
- **TSL Compute & Barrier Races**: Ping-pong `StorageBufferNode` particle/fluid passes or WGSL workgroup synchronization issues.
- **SDF / Raymarching Artifacts**: Thin-wall tunneling, Lipschitz over-relaxation from fBm noise, or Beer-Lambert shadow banding.
- **Splat Sorting & Occlusion**: Depth-compositing Spark.js `.spz`/RAD splats with translucent meshes or camera-delta sort gating.

### `/learn` Incident Capture Triggers
Record reusable rules whenever a session uncovers:
- Unfreed GPU memory (missing `.dispose()` on geometries, textures, `PMREMGenerator` targets, or `splatMesh.dispose()`).
- Loader pool exhaustion (creating `KTX2Loader` / `DRACOLoader` inside React components instead of module singletons) or R3F React 19 Strict Mode double-mount leaks.
- OpenUSD/USDZ PBR conversion drift (roughness/metallic channel extraction, sRGB data maps, `transmission` fallback).

### `/automatic-choose-skills` Sibling Handoffs
- **`playwright-cli`**: Headless browser screenshot capture, WebGL/WebGPU console-error checks, and non-blank canvas verification under SwiftShader/Vulkan CI flags.
- **`video-edit-and-generator`**: Turning recorded 3D camera flythroughs or Blender turntables into beat-synced Reels/trailers with `-14 LUFS` audio.
- **`image-generate`**: Generating custom skyboxes, reference moodboards, seamless surface decals, or 2D fallback hero frames.
- **`web-accessibility-wcag`**: Full WCAG 2.2 AA/AAA keyboard navigation, `aria-live` state telemetry, and contrast-scrim audits over WebGL canvases.

## 4. Real-Time Execution & Research Workflow

### Step 1: Classify Operating Mode & Select Stack
| Mode | Trigger | Core Deliverable | Non-Negotiable Rule |
| :--- | :--- | :--- | :--- |
| **MODE A — Creative Visual** | 3D renders, product shots, isometric dioramas, clay/wireframe breakdowns | 2D render, Blender scene, or optimized `.glb`/`.usdz` asset | Distinguish 2D image vs 3D model vs rendered scene |
| **MODE B — Interactive Engineering** | 3D websites, configurators, digital twins, Gaussian splats, WebXR | Responsive, accessible interactive 3D app | Every interactive-looking object must work |
| **MODE C — Hybrid Creative / 3D Portfolio** | Custom 3D asset/illusion/AI video hero + interactive web portfolio | High-craft visual showcase + real-time experience | Validate visual storytelling, motion pacing, AND engineering reliability |

### Step 2: 10-Stage Orchestration Lifecycle
1. **DISCOVER** -> Inspect repo, dependencies (`three`, `@react-three/fiber`, React 19), target devices, and local tools (`blender`, `gltf-transform`, `node`).
2. **CLASSIFY** -> Assign Mode A, B, or C and define exact output artifact(s) and aspect ratio targets (`16:9` desktop, `9:16` mobile).
3. **RESEARCH** -> Verify `WebGPURenderer` + TSL vs WebGL 2 APIs, Spark.js `.spz`/RAD compatibility, and asset licenses via `search_web` when versions matter.
4. **DESIGN** -> Define camera framing, lighting rig, material model, **wireframe/clay breakdown toggle**, typography layering, and interaction contracts (`INPUT -> EVENT -> STATE -> SCENE -> FEEDBACK`).
5. **PLAN** -> Modularize UI, scene, camera, lighting, geometry, materials, animation, physics, interaction, and state. *(Present plan if >3 files.)*
6. **BUILD** -> Implement with deterministic seeds where procedural, TSL node materials for cross-backend shader portability, `device.lost` recovery, and zero per-frame allocations inside `useFrame`.
7. **INTEGRATE** -> Wire UI controls, AI hero assets/videos, loading/empty/error/WebGL-fallback states, and `.dispose()` cleanup.
8. **TEST** -> Verify via `playwright-cli` or browser runner: zero console errors, `device.lost`/`webglcontextlost` survival, multi-angle checks, and mobile viewport.
9. **OPTIMIZE** -> Measure FPS, draw calls, triangles, and VRAM (`width * height * 4 * 1.33` uncompressed vs KTX2); apply `InstancedMesh`, `frameloop="demand"`, `gltf-transform` (**Draco/Meshopt + KTX2 ETC1S/UASTC**), LOD, and adaptive DPR.
10. **DELIVER** -> Report verified behavior, changed files, and performance measurements honestly.

## 5. Pro-Max Reference Library (Progressive Disclosure)
Load **only** what the current task needs:
- **Core Rendering & Compute**: [rendering-architecture.md](./references/rendering-architecture.md) | [threejs-and-webgpu.md](./references/threejs-and-webgpu.md)
- **Gaussian Splatting & Spatial Web (WebXR / USDZ / AR)**: [gaussian-splatting-and-spatial-web.md](./references/gaussian-splatting-and-spatial-web.md)
- **Interactive 3D Portfolios & Reel-Proven Patterns**: [3d-portfolio-and-storytelling.md](./references/3d-portfolio-and-storytelling.md)
- **Shaders, Raymarching, SDFs & Lighting**: [shaders-materials-lighting.md](./references/shaders-materials-lighting.md)
- **Blender, Geometry Nodes, `bpy` & MCP**: [blender-and-procedural-3d.md](./references/blender-and-procedural-3d.md)
- **AI 3D Generation & Retopology Pipeline**: [ai-3d-generation.md](./references/ai-3d-generation.md)
- **Physics (Rapier / Jolt) & Animation**: [physics-and-animation.md](./references/physics-and-animation.md)
- **Optical Illusions & Portals**: [optical-illusion-laboratory.md](./references/optical-illusion-laboratory.md)
- **Immersive Web UX & Interaction Contracts**: [immersive-web-experiences.md](./references/immersive-web-experiences.md)
- **Performance (KTX2/Draco/Meshopt) & WCAG**: [performance-accessibility.md](./references/performance-accessibility.md)
- **Digital Twins & Data Visualization**: [digital-twins-and-visualization.md](./references/digital-twins-and-visualization.md)
- **Prompt Engineering for 3D**: [prompt-engineering.md](./references/prompt-engineering.md)

**Implementation Examples**:
- [interactive-product-viewer.md](./examples/interactive-product-viewer.md)
- [anamorphic-illusion.md](./examples/anamorphic-illusion.md)
- [procedural-environment.md](./examples/procedural-environment.md)
- [immersive-landing-page.md](./examples/immersive-landing-page.md)

## 6. Verification Gates & Quality Standards
- **GATE A–D (Architecture, Visual, Functionality, Compatibility)**: Modular scene graph; zero dead controls; WebGPU has `device.lost` recovery + WebGL 2 / 2D fallback; desktop (`16:9`) & mobile (`9:16`) verified.
- **GATE E–H (Performance, Accessibility, Reliability, Delivery)**: Target 60 FPS on capable devices (non-blank render + draw-call check under headless SwiftShader CI); KTX2/Draco/Meshopt budgets respected; keyboard nav + `prefers-reduced-motion`; `.dispose()` cleanup; honest evidence-based report.
- **Portable Skill Validator** *(run from this skill directory or pass relative path from repo root)*:
  ```bash
  python scripts/validate_skill.py
  ```

## 7. Veteran Anti-Patterns & 2026–2040 Invariants
- **Monolithic Scene Component**: Mixing UI, Rapier physics, lighting, and TSL shaders inside one file.
- **Unchecked AI Meshes**: Shipping raw TRELLIS/Hunyuan3D/Tripo/Meshy/Rodin exports without manifold repair, UV re-packing, meter-scale normalization, and normal validation.
- **Raw `onBeforeCompile` / GLSL-Only Hacks**: Breaks WGSL compilation in `WebGPURenderer`; standardize on portable TSL node materials (`three/tsl`).
- **React State in `useFrame` & Unclamped Delta**: Calling `setState` per frame destroys FPS; omitting `Math.min(delta, 0.1)` teleports physics after background tab throttling.
- **Dynamic `trimesh` Colliders**: Strictly reserve `trimesh` for static environment geometry; use primitives/convex hulls for dynamic bodies.
- **Uncompressed 4K PNG Textures**: Three 2K PNG maps consume `~67 MB` VRAM; transcode to KTX2 (`ETC1S` for albedo, `UASTC` for normal/roughness/metalness).
- **USDZ Silent Material Drift**: Always audit glTF-to-USDZ conversions on iOS Quick Look for split roughness/metallic channels and `raw` linear data-map color spaces.
