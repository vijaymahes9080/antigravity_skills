# Three.js, React Three Fiber v9 & WebGPU / TSL

## 1. React 19 + React Three Fiber (R3F) v9 Best Practices

### Architecture & Strict Mode Safety
- **Factory `extend`**: Avoid global JSX catalog bloat in R3F v9 — use `const Controls = extend(OrbitControls)` so custom classes are typed and collision-free.
- **Strict Mode Double-Mount**: React 19 mounts, unmounts, and remounts components twice in dev. Keep `DRACOLoader` / `KTX2Loader` / `MeshoptDecoder` as module-level singletons, guard async `renderer.init()` with an `AbortController` or cancellation flag, and return a cleanup function from `useEffect` that calls `.dispose()` on per-component geometries, materials, textures, and `PMREMGenerator` render targets.
- **External Loader Instances**: Reuse pre-configured `GLTFLoader` / `KTX2Loader` instances with `useLoader` for pooling and consistent decoder setup. Never re-instantiate `KTX2Loader` per model—each instance spins up a fresh Web Worker pool and exhausts browser worker limits.

### WebGPU `device.lost` & WebGL Context Recovery
- **`WebGPURenderer` Async Init Guard**: Always `await renderer.init()` before compiling materials, invoking `renderer.computeAsync()`, or rendering a frame. Calling `renderer.render()` before `init()` resolves throws cryptic backend-undefined errors.
- **Handling `device.lost` (GPU Reset / Sleep / VRAM OOM)**:
  ```ts
  const backend = renderer.backend as { device?: GPUDevice };
  backend.device?.lost.then((info) => {
    if (info.reason === 'destroyed') return; // Intentional unmount
    console.warn('WebGPU device lost:', info.message);
    teardownSceneResources();
    remountRendererWithBackoff(); // Re-run renderer.init() or fall back to WebGL 2
  });
  ```
- **Context-Loss Fallback**: If `device.lost` triggers twice within 10 seconds (driver crash or mobile VRAM pressure), automatically step down to the WebGL 2 backend or a reduced quality tier (`dpr: 1`, shadows off, compressed textures only).

### Render Loop Discipline
- **Never call `setState` inside `useFrame`** — mutate refs directly or use transient store subscriptions.
- Clamp `delta` (`Math.min(delta, 0.1)`) so tab-switching never causes animation or physics spikes.
- **Demand-Driven Rendering**: For product viewers, configurators, and mostly-static scenes, use `<Canvas frameloop="demand">` and call `invalidate()` on `OrbitControls` `change` or imperative updates to slash mobile battery drain.
- **Memoize Expensive Resources**: Wrap procedural geometries/materials in `useMemo` and avoid recreating them inside render bodies.

### Camera & Controls
- Clamp `OrbitControls`: set `minDistance`, `maxDistance`, `maxPolarAngle` (`Math.PI / 2 - 0.05` to avoid floor clipping), and `enableDamping`.
- Use frame-rate-independent damping (`THREE.MathUtils.damp(current, target, lambda, delta)`) for smooth camera presets.

### Asset Loading Pipeline
- Use `GLTFLoader` + `DRACOLoader` + `MeshoptDecoder` + `KTX2Loader` for production `.glb` assets.
- Wrap async loaders in `<Suspense fallback={<LoadingState />}>` and an Error Boundary with a recovery action.
- Configure `outputColorSpace = THREE.SRGBColorSpace` and `toneMapping = THREE.ACESFilmicToneMapping` (exposure `1.0`–`1.2`).

---

## 2. WebGPU (`WebGPURenderer`) & TSL (Three.js Shading Language)

### Why TSL Replaces Legacy GLSL Hacks
TSL compiles a **single type-safe JS/TS node graph** natively to **WGSL** (WebGPU) and **GLSL** (WebGL 2 fallback). Avoid legacy `material.onBeforeCompile()` string injection.

```ts
import { WebGPURenderer, MeshStandardNodeMaterial } from 'three/webgpu';
import { color, uv, sin, time, uniform, positionLocal } from 'three/tsl';

const renderer = new WebGPURenderer({ antialias: true, powerPreference: 'high-performance' });
await renderer.init(); // Mandatory async init before first render or GPU readback

const uAmp = uniform(0.15);
const material = new MeshStandardNodeMaterial();
material.colorNode = color(0x38bdf8);
material.positionNode = positionLocal.add(sin(time.add(uv().x.mul(6.28))).mul(uAmp));
```

### Compute Shaders & Post-Processing
- **Compute Shaders**: Use `StorageBufferNode` (`storage(attribute, 'vec3', count)`) with consistent workgroup sizes (e.g., `[64, 1, 1]` or `[16, 16, 1]`) and `renderer.computeAsync(computeNode)` for >50k particles or GPU procedural deformation. Guard with WebGL 2 fallback when WebGPU is unavailable.
- **Native TSL Post-Processing**: Chain bloom, depth of field, and color grading via Three.js node-based post-processing so effects stay portable across WebGPU and WebGL 2.
- **Modular Shader Functions**: Decompose reusable effects into pure TypeScript functions returning TSL nodes.

---

## 3. Common Pitfalls to Avoid
- **Mixing Raw GLSL Snippets in TSL**: Breaks WGSL compilation — stick to native TSL math/flow nodes.
- **Z-fighting**: Offset coplanar decals/floors by `0.002`–`0.01` or use `polygonOffset`.
- **Shadow acne & peter-panning**: Tune `light.shadow.bias` (`-0.0005`), `normalBias` (`0.02`), and tighten shadow frustum bounds.
- **Blurry retina canvas**: Use `dpr={[1, 2]}` (or adaptive DPR via Drei `<PerformanceMonitor>`).
- **Heavy Drei Overlays on Masses**: Components like `<Edges>` or `<Outlines>` clone geometries per mesh and multiply draw calls — use a single full-screen post-processing pass instead.
