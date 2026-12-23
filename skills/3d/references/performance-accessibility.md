# Web Performance, glTF Compression & Accessibility (WCAG)

## 1. Performance Budgets by Device Tier

Use **60 FPS** (`16.6ms` frame budget) as a target on capable desktop/modern mobile devices, never an unconditional guarantee.

| Metric | Desktop High | Mobile / Low-End | Optimization Lever |
| :--- | :--- | :--- | :--- |
| **Draw Calls** | ≤ 100 | ≤ 40 | `InstancedMesh`, `<Instances>`, `mergeGeometries`, texture atlases |
| **Triangles** | ≤ 500k | ≤ 150k | Decimation, LOD (`THREE.LOD` / Drei `<Detailed>`), frustum culling |
| **DPR** | `[1, 2]` | `[1, 1.5]` | Adaptive DPR (`<PerformanceMonitor>` in Drei) |
| **Hero GLB Weight** | ≤ 4 MB | ≤ 2 MB | `gltf-transform` / `gltfpack` (**Draco/Meshopt + KTX2**) |
| **Textures** | ≤ 2048px, KTX2 | ≤ 1024px, KTX2 | Basis Universal (`ETC1S` albedo, `UASTC` normal/roughness/metalness) |
| **Shadow Map** | `2048x2048` | `1024x1024` or Contact Shadow | Disable real-time shadows on low-end tier |
| **Post-Processing** | Bloom/SMAA allowed | Disabled or minimal | Gate behind quality tier |

---

## 2. Production glTF Compression Pipeline

### Geometry: Draco vs Meshopt
| Format | Extension | Best For | Trade-Off |
| :--- | :--- | :--- | :--- |
| **Draco** | `KHR_draco_mesh_compression` | Minimum download size on static heavy geometry | WASM decode pause before first frame; meshes only |
| **Meshopt** | `EXT_meshopt_compression` | Animations, skinning, streaming & progressive loading | Extremely fast decode; slightly larger raw static mesh payload |

### Textures: KTX2 + Basis Universal (`KHR_texture_basisu`)
Standard PNG/JPEG textures decompress fully into CPU/GPU memory, spiking VRAM. **KTX2** stays compressed *inside* GPU VRAM (often cutting VRAM by **75%+**) and transcodes natively to ASTC / BC7 / ETC2 per device:
- **`ETC1S`**: Smallest file size — ideal for **albedo / baseColor / emissive** maps.
- **`UASTC`**: Higher precision, fewer artifacts — required for **normal, roughness, metalness, and AO** maps.

### Standard CLI Tooling
- **`gltf-transform`** (Node.js CLI/SDK): Deduplicate, weld, resize, apply Draco/Meshopt, and transcode KTX2 in one scripted pipeline.
- **`gltfpack`** (`meshoptimizer`): Fast single-command simplification, quantization, Meshopt compression, and KTX2 packing.
- **`gltf.report`**: Browser-based visual inspector for auditing draw calls, triangles, VRAM footprint, and compression results.

### Runtime Loader Setup
Initialize `DRACOLoader`, `MeshoptDecoder`, and `KTX2Loader` (with `basis_transcoder.js`/`.wasm` path) once and reuse them across scene loads.

---

## 3. Capability-Aware Rendering Paths
1. **Desktop High**: Full PBR/TSL, IBL, soft shadows, optional subtle bloom, `dpr={[1, 2]}`.
2. **Mobile / Reduced Effects**: `frameloop="demand"` where possible, lower shadow res or baked contact shadows, `dpr={[1, 1.5]}`, no heavy post-processing.
3. **Non-WebGL / Failed Context**: Static high-res render + complete semantic HTML specs.

---

## 4. Accessibility & Responsible Design (WCAG 2.2 AA)

1. **Keyboard Navigation**: Every 3D action (camera presets, variant selection, shading breakdown toggle, periodic skill tiles, reset) reachable via `Tab` + `Enter`/`Space` or arrow keys.
2. **Screen Readers**: `role="img"` + descriptive `aria-label` on `<canvas>` (or `aria-hidden="true"` when mirrored in semantic HTML). Announce state changes via `aria-live="polite"`.
3. **Reduced Motion (`prefers-reduced-motion: reduce`)**: Stop auto-rotation, ambient floating, parallax, and aggressive scroll-jacking. Provide instant or gentle cross-fade transitions.
4. **Never Hide Essential Info**: Critical specs, pricing, navigation, and telemetry live in accessible DOM text, never exclusively inside 3D textures.
5. **Touch Targets & Contrast**: Minimum `44x44px` interactive controls and ≥ `4.5:1` text contrast over 3D backgrounds (backdrop blur/scrims).
