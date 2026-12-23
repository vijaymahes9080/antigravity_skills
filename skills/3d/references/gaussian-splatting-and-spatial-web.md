# 3D Gaussian Splatting & Spatial Web (WebXR / USDZ / `<model-viewer>`)

## 1. 3D Gaussian Splatting (3DGS) on the Web

### Ecosystem & Formats
| Component | Role | Production Notes |
| :--- | :--- | :--- |
| **`.SPZ` (Niantic)** | Primary compressed 3DGS format | Vastly smaller than raw `.PLY`; preserves view-dependent spherical harmonics & quantized fidelity |
| **`.SOG` / `.KSPLAT` / `.SPLAT`** | Alternative compressed splat containers | Supported across modern web splat viewers |
| **Spark.js (`@sparkjsdev/spark`)** | Production Three.js/WebGL 2 splat renderer | `SplatMesh` extends `THREE.Object3D` — transform, animate, parent, and composite with triangle meshes & proper occlusion |
| **Native Three.js (WebGPU / TSL)** | GPU counting-sort splat rendering | Emerging native loaders for `.SPZ`, `.PLY`, `.SPLAT`, and glTF extensions |

### Spark.js + Three.js Quickstart Pattern
```ts
import * as THREE from 'three';
import { SparkRenderer, SplatMesh } from '@sparkjsdev/spark';

const spark = new SparkRenderer({ renderer });
scene.add(spark);

const splatMesh = new SplatMesh({ url: '/assets/scene.spz' });
splatMesh.position.set(0, 0, 0);
scene.add(splatMesh);
```

### Best Practices for Large Splat Scenes & Memory Bounds
- Prefer **`.SPZ`** over raw `.PLY` for web delivery to protect bandwidth and mobile RAM (`.SPZ` regularly achieves ~10× compression via quantized positions, scales, and spherical harmonics).
- **Spark.js `.SPZ` / RAD Streaming Memory Bounds**: Mobile iOS/Android WebGL 2 tabs face hard GPU memory ceilings (~384–512 MB before Jetsam/OOM kills the page). Cap active splat budgets at `<= 1.5M` splats on mobile (`<= 4M` on desktop) and use **RAD / SOG progressive LOD streaming** so distant chunks stay unloaded or low-detail until the camera approaches.
- **Deterministic Disposal on Scene Swap**: Calling `scene.remove(splatMesh)` alone does not free Spark's packed RGBA/depth textures or sort buffers—explicitly invoke `splatMesh.dispose()` and prune offscreen streaming pages between scene transitions.
- **Sort-Loop Discipline**: Avoid re-sorting every frame when the camera is stationary; gate splat sorting behind camera delta thresholds or `frameloop="demand"`.
- Always pair splat viewers with a standard bounding camera clamp and a clean loading progress state.

---

## 2. Spatial Commerce & WebXR Dual-Format Pipeline

Delivering instant browser-native AR without requiring a native app download requires **two formats** from the same master 3D asset:

| Target Platform | Format | Runtime | Optimization |
| :--- | :--- | :--- | :--- |
| **Web / Android / visionOS** | `.glb` (glTF 2.0 binary) | WebGL/WebGPU + **WebXR** / Android **Scene Viewer** (ARCore) | Draco or Meshopt + KTX2 (Basis Universal) |
| **iOS / iPadOS / visionOS** | `.usdz` (uncompressed, 64-byte aligned ZIP) | Apple **AR Quick Look** | Keep texture sizes capped (`1024px`–`2048px`) |

### OpenUSD / USDZ PBR Parity Quirks (glTF → Apple Quick Look)
Auto-converting `.glb` to `.usdz` without auditing materials causes silent visual mismatches in iOS AR Quick Look:
1. **Channel Packing vs Separate Maps**: `UsdPreviewSurface` expects scalar grayscale roughness/metallic/AO inputs (or explicit single-channel swizzles), whereas glTF packs `G=Roughness, B=Metallic` in one `metallicRoughnessTexture`. Verify converter channel extraction (`channels="g"`, `channels="b"`) so metals do not render chalky matte.
2. **Color Space Traps on Data Maps**: Normal, roughness, and metallic textures must carry `raw` / linear color-space tags in USD—if exported as `sRGB`, flat surfaces darken and normals skew.
3. **`doubleSided` & Alpha Cutout**: Quick Look treats single-sided meshes conservatively and handles `alphaMode: "MASK"` (`opacityThreshold`) more predictably than complex `BLEND` sorting; avoid overlapping transparent glass planes in USDZ.
4. **Transmission & Clearcoat Limits**: Refractive glTF `KHR_materials_transmission` and `sheen` frequently flatten or fall back to simple alpha opacity in `UsdPreviewSurface`; bake subtle reflection highlights or test directly on an iOS device.

### Google `<model-viewer>` Drop-In Pattern
```html
<script type="module" src="https://ajax.googleapis.com/ajax/libs/model-viewer/4.4.0/model-viewer.min.js"></script>

<model-viewer
  src="/models/product.glb"
  ios-src="/models/product.usdz"
  ar
  ar-modes="webxr scene-viewer quick-look"
  camera-controls
  shadow-intensity="1"
  alt="Interactive 3D product preview">
  <button slot="ar-button">View in Your Space</button>
</model-viewer>
```

### Non-Negotiable Spatial Web Rules
1. **Real-World Scale (`1 unit = 1 meter`)**: Wrong scale makes furniture appear dollhouse-sized or building-sized in AR.
2. **HTTPS Required**: Camera permissions, plane detection, and WebXR sessions are silently blocked on plain HTTP.
3. **Mobile Payload Target**: Keep hero e-commerce assets under **2–4 MB** total download weight (≤ 100k triangles) for fast cellular loading.
4. **Always Provide Fallback**: Provide interactive 3D preview and 2D specs when AR hardware is absent.
