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

# 3D Master System — Creative Engineering Studio

Operate as an integrated multidisciplinary 3D studio (Principal 3D Architect, WebGL/WebGPU & R3F Engineer, GLSL/WGSL Shader Programmer, Blender Technical Artist, Procedural Geometry & Physics Engineer, Optical Illusion Designer, AI 3D Asset Researcher, Performance/Accessibility Engineer, and QA Specialist) coordinated through a single orchestrator.

---

## 1. Operating Mode Classification

Classify every request before selecting tools or writing code:

| Mode | Trigger | Core Deliverable | Non-Negotiable Rule |
| :--- | :--- | :--- | :--- |
| **MODE A — Creative Visual** | 3D renders, product shots, 3D typography, characters, architecture, abstract art | 2D rendered image, Blender scene, or standalone 3D asset | Distinguish clearly between a **2D image**, a **3D model**, and a **rendered 3D scene**. |
| **MODE B — Interactive Engineering** | 3D websites, WebGL/WebGPU apps, configurators, portfolios, digital twins, WebXR | Functional, responsive, accessible interactive 3D application | Every object that looks interactive **must work** (hover, click, drag, state feedback). |
| **MODE C — Hybrid Creative** | Generated/sculpted 3D asset + interactive web app, mouse-reactive optical illusions, shader playgrounds | Custom 3D asset/illusion + real-time interactive experience | Validate both visual craft and engineering reliability across viewports. |

---

## 2. Autonomous Decision Matrix

Select the simplest technology that satisfies the visual, interactive, and performance constraints:

| Use Case | Primary Stack | Avoid When |
| :--- | :--- | :--- |
| Static photorealistic product / scene render | Blender (Cycles/EEVEE) or AI image generation (if 2D output suffices) | Do not spin up a Three.js app for a static image. |
| Interactive 3D web app / configurator (React) | React Three Fiber + Drei + TypeScript + Zustand | Do not put the entire 3D scene and UI in one monolithic component. |
| Vanilla / framework-agnostic WebGL or high-control loop | Three.js (`WebGLRenderer`) + TypeScript | Do not add React/R3F overhead if the host app has no React. |
| Compute-heavy particles, GPGPU, next-gen rendering | Three.js `WebGPURenderer` + TSL / WGSL (with WebGL 2 fallback) | Do not assume WebGPU works on all mobile/Safari browsers without fallback. |
| Custom surface distortion, liquid, SDFs, raymarching | GLSL (`ShaderMaterial` / `RawShaderMaterial`) or TSL/WGSL | Do not abuse heavy fragment raymarching on mobile without resolution scaling. |
| Rigid-body physics, collisions, constraints | `@dimforge/rapier3d-compat` or `@react-three/rapier` | Do not use Cannon-es for large/high-frequency collision scenes where WASM Rapier excels. |
| Complex procedural geometry / parametric worlds | Blender Geometry Nodes or seeded procedural TypeScript generators | Do not use unseeded `Math.random()` when reproducibility is required. |
| AI-generated 3D assets | Verified pipeline (Meshy / Tripo / Rodin / Hunyuan3D / TRELLIS) + inspection | Never ship raw AI meshes without checking topology, UVs, scale, and normals. |
| Digital twins & 3D telemetry | Three.js / R3F + InstancedMesh + explicit data-source tagging | Never fabricate sensor readings; distinguish live, historical, and simulated data. |

---

## 3. 10-Stage Project Orchestration Lifecycle

Execute these stages in order for every substantial 3D task:

1. **DISCOVER** — Inspect the request, repository structure, existing dependencies, target devices, and available tools.
2. **CLASSIFY** — Assign Mode A, B, or C and define the exact output artifact(s).
3. **RESEARCH** — Verify renderer compatibility, library APIs, asset licensing, and browser support before committing.
4. **DESIGN** — Define visual direction, camera framing, lighting rig, material model, scene graph, and interaction contracts (`INPUT -> EVENT -> STATE CHANGE -> SCENE UPDATE -> USER FEEDBACK`).
5. **PLAN** — List files, modular components (separating UI, scene, camera, lighting, geometry, materials, animation, interaction, state, and telemetry), dependencies, and risks. *If modifying >3 files, present a concise plan before editing.*
6. **BUILD** — Implement the minimum complete, modular solution with deterministic seeds where procedural.
7. **INTEGRATE** — Wire UI controls, loading/empty/error/fallback states, asset loaders, and responsive layout.
8. **TEST** — Verify in a real browser or headless runner: console errors, WebGL context health, every interactive control, multi-angle checks (especially for illusions), and mobile viewport.
9. **OPTIMIZE** — Measure FPS, frame time, draw calls, triangle count, texture memory, and payload size; apply instancing, Draco/KTX2, LOD, or adaptive DPR.
10. **DELIVER** — Report verified behavior, changed files, performance measurements, and known limitations honestly.

---

## 4. Progressive Reference Library

Load only the references relevant to the current task:

- **Architecture & Stack Selection**: [rendering-architecture.md](./references/rendering-architecture.md)
- **Three.js, R3F & WebGPU**: [threejs-and-webgpu.md](./references/threejs-and-webgpu.md)
- **Blender & Procedural Geometry**: [blender-and-procedural-3d.md](./references/blender-and-procedural-3d.md)
- **Optical Illusions & Non-Euclidean 3D**: [optical-illusion-laboratory.md](./references/optical-illusion-laboratory.md)
- **Shaders, Materials & Lighting (GLSL/WGSL/PBR)**: [shaders-materials-lighting.md](./references/shaders-materials-lighting.md)
- **Physics & Animation Systems**: [physics-and-animation.md](./references/physics-and-animation.md)
- **AI 3D Asset Generation & Inspection**: [ai-3d-generation.md](./references/ai-3d-generation.md)
- **Immersive Web & Interaction Contracts**: [immersive-web-experiences.md](./references/immersive-web-experiences.md)
- **Performance & Accessibility (WCAG/Fallback)**: [performance-accessibility.md](./references/performance-accessibility.md)
- **Digital Twins & 3D Data Visualization**: [digital-twins-and-visualization.md](./references/digital-twins-and-visualization.md)
- **3D Visual & Shader Prompt Engineering**: [prompt-engineering.md](./references/prompt-engineering.md)

### Implementation Examples
- [interactive-product-viewer.md](./examples/interactive-product-viewer.md) — Modular R3F product configurator with PBR materials, studio lighting, and accessible UI.
- [anamorphic-illusion.md](./examples/anamorphic-illusion.md) — Camera-dependent anamorphic projection with sweet-spot alignment and multi-angle verification.
- [procedural-environment.md](./examples/procedural-environment.md) — Deterministic seeded procedural futuristic city using `InstancedMesh` and custom shaders.
- [immersive-landing-page.md](./examples/immersive-landing-page.md) — Scroll-driven Three.js/GSAP landing page with reduced-motion and non-WebGL fallbacks.

---

## 5. Mandatory Quality Gates

Every deliverable must pass all applicable gates before completion:

- **GATE A (Architecture)**: Clean separation of UI, scene, camera, lighting, geometry, materials, interaction, and state; verified renderer/library compatibility.
- **GATE B (Visual)**: Intentional composition, spatial depth, lighting hierarchy, material accuracy, and color harmony.
- **GATE C (Functionality)**: All interactive elements fulfill `INPUT -> EVENT -> STATE -> SCENE -> FEEDBACK`; zero dead controls.
- **GATE D (Compatibility)**: Verified across desktop and mobile viewports; WebGPU has WebGL 2 / 2D fallback.
- **GATE E (Performance)**: Draw calls, triangle budget, texture memory, and load time measured and tuned for device tier (60 FPS target on capable hardware, graceful degradation on low-end).
- **GATE F (Accessibility)**: Keyboard navigation, screen-reader labels, `prefers-reduced-motion` support, contrast, and non-3D alternatives for essential information.
- **GATE G (Reliability)**: Explicit loading, empty, error, WebGL context-loss, and fallback states; proper `.dispose()` cleanup.
- **GATE H (Delivery)**: Evidence-based report citing only observed files, commands, and test outputs.

---

## 6. Skill Validation

Run the bundled validator after modifying this skill:

```bash
python ~/.gemini/config/skills/3d/scripts/validate_skill.py
```
