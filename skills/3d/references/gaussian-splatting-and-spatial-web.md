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

### Best Practices for Large Splat Scenes
- Prefer **`.SPZ`** over raw `.PLY` for web delivery to protect bandwidth and mobile RAM.
- Use **LOD / streaming loaders** (e.g., Spark RAD / SOG progressive streaming) for room-scale or outdoor architectural captures.
- Always pair splat viewers with a standard bounding camera clamp and a clean loading progress state.

---

## 2. Spatial Commerce & WebXR Dual-Format Pipeline

Delivering instant browser-native AR without requiring a native app download requires **two formats** from the same master 3D asset:

| Target Platform | Format | Runtime | Optimization |
| :--- | :--- | :--- | :--- |
| **Web / Android / visionOS** | `.glb` (glTF 2.0 binary) | WebGL/WebGPU + **WebXR** / Android **Scene Viewer** (ARCore) | Draco or Meshopt + KTX2 (Basis Universal) |
| **iOS / iPadOS / visionOS** | `.usdz` (uncompressed, 64-byte aligned ZIP) | Apple **AR Quick Look** | Keep texture sizes capped (`1024px`–`2048px`) |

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
