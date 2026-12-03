---
name: 3d
description: >-
  Autonomous 3D Creative Engineering Intelligence for designing, generating,
  programming, simulating, and deploying 3D visual experiences across Three.js,
  WebGL 2, WebGPU, React Three Fiber, Blender, GLSL/WGSL shaders, Rapier/Cannon
  physics, optical illusions, procedural geometry, AI 3D asset pipelines, and
  real-time digital twins. Use when creating 3D artwork/renders, interactive 3D
  websites/configurators, optical illusions, procedural environments, custom
  shaders, or 3D data visualizations.
---

# Master 3D Creative Engineering Studio

## 1. Intended Role & Domain
- **Primary Domain**: 3D Graphics, WebGL/WebGPU, Shaders, Physics & Procedural Geometry
- **Target Roles**: Principal 3D Architect, R3F/Three.js Engineer, GLSL/WGSL Shader Programmer, Blender Technical Artist
- **Architectural Layer**: Layer 2 (Specialized Creative & Interactive 3D Engineering)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "3d", "three.js", "react three fiber", "webgl", "webgpu", "glsl", "wgsl", "blender", "rapier physics", "optical illusion", "procedural geometry", "digital twin".
- **Explicit Exclusions**:
  - Do NOT spin up a Three.js app for a static 2D image render (use Blender or AI image generation).
  - Do NOT add React/R3F overhead if the host app has no React.

## 3. Real-Time Execution & Research Workflow

### Step 1: Classify Operating Mode & Select Stack
| Mode | Trigger | Core Deliverable | Non-Negotiable Rule |
| :--- | :--- | :--- | :--- |
| **MODE A — Creative Visual** | 3D renders, product shots, characters, architecture | 2D render, Blender scene, or 3D asset | Distinguish 2D image vs 3D model vs rendered scene |
| **MODE B — Interactive Engineering** | 3D websites, configurators, digital twins, WebXR | Responsive, accessible interactive 3D app | Every interactive-looking object must work |
| **MODE C — Hybrid Creative** | Custom 3D asset/illusion + interactive web app | Asset/illusion + real-time experience | Validate both visual craft and engineering reliability |

### Step 2: 10-Stage Orchestration Lifecycle
1. **DISCOVER** → Inspect repo, dependencies, target devices, and available tools.
2. **CLASSIFY** → Assign Mode A, B, or C and define exact output artifact(s).
3. **RESEARCH** → Verify renderer compatibility, library APIs (via `search_web` for Three.js/R3F/WebGPU breaking changes), and asset licensing. Probe local node/blender/GPU tooling before scaffolding.
4. **DESIGN** → Define camera framing, lighting rig, material model, and interaction contracts (`INPUT -> EVENT -> STATE -> SCENE -> FEEDBACK`).
5. **PLAN** → Modularize UI, scene, camera, lighting, geometry, materials, animation, interaction, and state. *(Present plan if >3 files.)*
6. **BUILD** → Implement with deterministic seeds where procedural.
7. **INTEGRATE** → Wire UI controls, loading/empty/error/WebGL-fallback states, and `.dispose()` cleanup.
8. **TEST** → Verify in real browser/headless runner: console errors, WebGL context, multi-angle checks, mobile viewport.
9. **OPTIMIZE** → Measure FPS, draw calls, triangles, texture memory; apply `InstancedMesh`, Draco/KTX2, LOD, or adaptive DPR.
10. **DELIVER** → Report verified behavior, changed files, and performance measurements honestly.

## 4. Efficiency, Effectiveness & Creativity
- **Progressive Reference Library** (load only what the task needs):
  - [rendering-architecture.md](./references/rendering-architecture.md) | [threejs-and-webgpu.md](./references/threejs-and-webgpu.md)
  - [blender-and-procedural-3d.md](./references/blender-and-procedural-3d.md) | [optical-illusion-laboratory.md](./references/optical-illusion-laboratory.md)
  - [shaders-materials-lighting.md](./references/shaders-materials-lighting.md) | [physics-and-animation.md](./references/physics-and-animation.md)
  - [ai-3d-generation.md](./references/ai-3d-generation.md) | [immersive-web-experiences.md](./references/immersive-web-experiences.md)
  - [performance-accessibility.md](./references/performance-accessibility.md) | [digital-twins-and-visualization.md](./references/digital-twins-and-visualization.md)
  - [prompt-engineering.md](./references/prompt-engineering.md)
- **Implementation Examples**: [interactive-product-viewer.md](./examples/interactive-product-viewer.md), [anamorphic-illusion.md](./examples/anamorphic-illusion.md), [procedural-environment.md](./examples/procedural-environment.md), [immersive-landing-page.md](./examples/immersive-landing-page.md).

## 5. Verification Gates & Quality Standards
- **GATE A–D (Architecture, Visual, Functionality, Compatibility)**: Modular scene graph; zero dead controls; WebGPU has WebGL 2 / 2D fallback; desktop & mobile verified.
- **GATE E–H (Performance, Accessibility, Reliability, Delivery)**: 60 FPS target; keyboard nav + `prefers-reduced-motion`; `.dispose()` cleanup; evidence-based report.
- **Skill Validator**:
  ```bash
  python ~/.gemini/config/skills/3d/scripts/validate_skill.py
  ```

## 6. Anti-Patterns & Edge Cases
- **Monolithic Scene Component**: Putting UI, physics, lighting, and shaders in one giant file.
- **Unchecked AI Meshes**: Shipping raw Meshy/Tripo/Rodin/Hunyuan3D meshes without checking topology, UVs, scale, and normals.
- **WebGL Memory Leaks**: Forgetting `.dispose()` on geometries, materials, and textures on unmount.
