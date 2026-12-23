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
  - Do NOT spin up a Three.js app for a static 2D image render (use Blender or AI image generation).
  - Do NOT add React/R3F overhead if the host app has no React.
  - Do NOT ship unoptimized raw AI meshes or unbounded `useState` calls inside `useFrame`.

## 3. Real-Time Execution & Research Workflow

### Step 1: Classify Operating Mode & Select Stack
| Mode | Trigger | Core Deliverable | Non-Negotiable Rule |
| :--- | :--- | :--- | :--- |
| **MODE A — Creative Visual** | 3D renders, product shots, isometric dioramas, clay/wireframe breakdowns | 2D render, Blender scene, or optimized `.glb`/`.usdz` asset | Distinguish 2D image vs 3D model vs rendered scene |
| **MODE B — Interactive Engineering** | 3D websites, configurators, digital twins, Gaussian splats, WebXR | Responsive, accessible interactive 3D app | Every interactive-looking object must work |
| **MODE C — Hybrid Creative / 3D Portfolio** | Custom 3D asset/illusion/AI video hero + interactive web portfolio | High-craft visual showcase + real-time experience | Validate visual storytelling, motion pacing, AND engineering reliability |

### Step 2: 10-Stage Orchestration Lifecycle
1. **DISCOVER** → Inspect repo, dependencies (`three`, `@react-three/fiber`, React version), target devices, and available tools (`blender`, `gltf-transform`, `node`).
2. **CLASSIFY** → Assign Mode A, B, or C and define exact output artifact(s) and aspect ratio targets (16:9 desktop, 9:16 mobile/reels).
3. **RESEARCH** → Verify renderer compatibility (`WebGPURenderer` + TSL vs WebGL 2), R3F v9 / React 19 APIs, and asset licensing via `search_web` when versions matter.
4. **DESIGN** → Define camera framing, lighting rig, material model, **wireframe/clay breakdown toggle** (when showcasing modeling craft), typography layering, and interaction contracts (`INPUT -> EVENT -> STATE -> SCENE -> FEEDBACK`).
5. **PLAN** → Modularize UI, scene, camera, lighting, geometry, materials, animation, physics, interaction, and state. *(Present plan if >3 files.)*
6. **BUILD** → Implement with deterministic seeds where procedural, TSL node materials for cross-backend shader portability, and clean ref mutation inside `useFrame`.
7. **INTEGRATE** → Wire UI controls, AI hero assets/videos (e.g., Google Flow talking intro or AI 3D meshes), loading/empty/error/WebGL-fallback states, and `.dispose()` cleanup.
8. **TEST** → Verify in real browser/headless runner: console errors, WebGL/WebGPU context, multi-angle checks (including sweet-spot vs off-axis for illusions), and mobile viewport.
9. **OPTIMIZE** → Measure FPS, draw calls, triangles, VRAM; apply `InstancedMesh`, `frameloop="demand"`, `gltf-transform` (**Draco/Meshopt + KTX2 ETC1S/UASTC**), LOD, and adaptive DPR.
10. **DELIVER** → Report verified behavior, changed files, and performance measurements honestly.

## 4. Pro-Max Reference Library (Progressive Disclosure)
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

## 5. Verification Gates & Quality Standards
- **GATE A–D (Architecture, Visual, Functionality, Compatibility)**: Modular scene graph; zero dead controls; WebGPU has automatic WebGL 2 / 2D fallback; desktop (16:9) & mobile (9:16) verified.
- **GATE E–H (Performance, Accessibility, Reliability, Delivery)**: 60 FPS target; KTX2/Draco/Meshopt budgets respected; keyboard nav + `prefers-reduced-motion`; `.dispose()` cleanup; honest evidence-based report.
- **Skill Validator**:
  ```bash
  python ~/.gemini/config/skills/3d/scripts/validate_skill.py
  ```

## 6. Anti-Patterns & Edge Cases
- **Monolithic Scene Component**: Putting UI, physics, lighting, and shaders in one giant file.
- **Unchecked AI Meshes**: Shipping raw TRELLIS/Hunyuan3D/Tripo/Meshy/Rodin meshes without topology, UV, scale, and normal inspection.
- **Raw `onBeforeCompile` / GLSL-only hacks**: Breaks WebGPU/WGSL compilation; prefer TSL node materials (`three/tsl`).
- **React State in `useFrame`**: Calling `setState` on every frame or collision destroys FPS.
- **Dynamic `trimesh` Colliders**: Strictly reserve `trimesh` for static environment geometry; use primitives/hulls for dynamic bodies.
- **WebGL/WASM Memory Leaks**: Forgetting `.dispose()` on geometries, materials, textures, or failing to unmount Rapier rigid bodies cleanly.
- **Uncompressed 4K PNG Textures**: Always downscale to 1K–2K and transcode to KTX2 (ETC1S for albedo, UASTC for normal/roughness/metalness).
