# Rendering Architecture & Stack Selection

## 1. Compatibility Matrix

Never assume every library works with every renderer or environment. Verify before scaffolding:

| Technology | Target Renderer | React Integration | Node / Headless | Key Constraints |
| :--- | :--- | :--- | :--- | :--- |
| **Three.js (`WebGLRenderer`)** | WebGL 2 (WebGL 1 deprecated in r163+) | `@react-three/fiber` (R3F) | Partial (needs headless-gl or Playwright) | GLSL shaders; manual `.dispose()` required outside R3F |
| **Three.js (`WebGPURenderer`)** | WebGPU with automatic WebGL 2 backend fallback | R3F v9+ (via `gl` factory) | Browser only | Uses TSL (Three Shading Language) / WGSL, not raw GLSL `ShaderMaterial` |
| **Babylon.js** | WebGL 2 & WebGPU | `react-babylonjs` | `NullEngine` for server physics/logic | Built-in inspector, Havok physics plugin, native WGSL/GLSL |
| **Rapier (`@dimforge/rapier3d-compat`)** | Engine-agnostic (WASM) | `@react-three/rapier` | Yes (WASM in Node) | Deterministic stepping; must sync transforms after `world.step()` |
| **GSAP + ScrollTrigger** | DOM + Three.js properties | `@gsap/react` (`useGSAP`) | No | Animate proxy objects or refs, never trigger React state per frame |

---

## 2. Modular 3D Web Architecture

Never place canvas setup, geometry, shaders, state, and UI in a single file. Use this separation:

```text
src/
├── state/              # Zustand / store (selected variant, camera preset, quality tier, reducedMotion)
├── scene/
│   ├── SceneCanvas.tsx # Canvas, WebGL context-loss handler, adaptive DPR, Suspense fallback
│   ├── CameraRig.tsx   # OrbitControls / damped camera transitions / bounds clamping
│   ├── LightingRig.tsx # Environment HDRI, key/fill/rim lights, contact shadows
│   ├── models/         # Geometry, GLTF/Draco loaders, procedural builders, instanced meshes
│   ├── materials/      # PBR presets, custom ShaderMaterial / TSL nodes
│   └── effects/        # Post-processing (EffectComposer) gated by quality tier
├── interaction/        # Raycasting, hover/click handlers, keyboard/scroll bindings
├── ui/                 # Accessible HTML overlay (controls, HUD, ARIA live regions, fallback view)
└── utils/              # Device capability detection, disposal helpers, seeded PRNG
```

---

## 3. Lifecycle & Memory Management

WebGL/WebGPU resources are **not** garbage-collected automatically when JS references drop.

1. **Always dispose** `geometry`, `material`, `texture`, and `renderTarget` on unmount or variant swap when managing Three.js imperatively.
2. **Reuse** geometries and materials across `InstancedMesh` instances rather than cloning per object.
3. **Handle WebGL Context Loss**:
   ```ts
   canvas.addEventListener('webglcontextlost', (e) => {
     e.preventDefault();
     setContextLost(true);
   });
   canvas.addEventListener('webglcontextrestored', () => {
     setContextLost(false);
   });
   ```
4. **Never allocate inside `useFrame` / `requestAnimationFrame`**: pre-allocate `THREE.Vector3`, `THREE.Quaternion`, `THREE.Matrix4`, and `THREE.Color` outside the render loop.
