# Three.js, React Three Fiber & WebGPU

## 1. Three.js & R3F Best Practices

### Render Loop Discipline
- Mutate `mesh.current.position`, `rotation`, and uniforms directly inside `useFrame((state, delta) => { ... })`.
- Clamp `delta` (`Math.min(delta, 0.1)`) so tab-switching does not cause physics or animation spikes.
- Never call `setState` inside `useFrame` — update refs or transient store subscriptions instead.

### Camera & Controls
- Clamp `OrbitControls`: set `minDistance`, `maxDistance`, `maxPolarAngle` (e.g., `Math.PI / 2 - 0.05` to prevent clipping under the floor), and `enableDamping`.
- For smooth camera preset transitions, damp `camera.position` and `controls.target` toward target `Vector3`s using frame-rate-independent damping (`THREE.MathUtils.damp(current, target, lambda, delta)`).

### Asset Loading Pipeline
- Use `GLTFLoader` + `DRACOLoader` + `KTX2Loader` for production `.glb` assets.
- Always wrap async loaders in `<Suspense fallback={<LoadingState />}>` and an Error Boundary with a clean recovery UI.
- Configure `renderer.outputColorSpace = THREE.SRGBColorSpace` and `renderer.toneMapping = THREE.ACESFilmicToneMapping` (with `toneMappingExposure` tuned around `1.0`–`1.2`).

---

## 2. WebGPU & TSL (Three Shading Language)

### When to Use WebGPU
- High-count particle simulations (>50,000 particles via compute shaders).
- Complex post-processing or instanced compute culling.
- Modern desktop/Chrome/Edge targets with an automatic WebGL 2 fallback.

### WebGPURenderer Pattern
```ts
import * as THREE from 'three/webgpu';

const renderer = new THREE.WebGPURenderer({ antialias: true, powerPreference: 'high-performance' });
await renderer.init(); // Required async initialization before first render
```
- **Shader Compatibility**: Raw GLSL `ShaderMaterial` does not run natively on WebGPU. Use **TSL** (`three/tsl`) node materials (`MeshStandardNodeMaterial`, `Fn(...)`, `uniform(...)`, `uv()`, `time`) so shaders compile to both WGSL (WebGPU) and GLSL (WebGL 2 fallback).
- **Compute Shaders**: Use `storage(attribute, 'vec3', count)` and `renderer.computeAsync(computeNode)` only when `renderer.backend.isWebGPUBackend` is true, or provide a CPU/instanced fallback for WebGL 2.

---

## 3. Common Pitfalls to Avoid
- **Z-fighting**: Never place coplanar decals/floors at identical `y`; offset by `0.002`–`0.01` or use `polygonOffset`.
- **Shadow acne & peter-panning**: Tune `light.shadow.bias` (`-0.0005`) and `normalBias` (`0.02`), and tighten the directional shadow camera frustum (`left/right/top/bottom`) to the visible hero area.
- **Blurry retina canvas**: Set `dpr={[1, 2]}` (or adaptive DPR) rather than unbounded `window.devicePixelRatio`.
