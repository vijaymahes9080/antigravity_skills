# AI 3D Asset Generation & Retopology Pipeline

## 1. Current Ecosystem Landscape (Open-Weights & Hosted)

| Tool / Model | Type | Input | Key Strength | Notes |
| :--- | :--- | :--- | :--- | :--- |
| **Microsoft TRELLIS / TRELLIS.2** | Open-weights (MIT) | Image / Text | Structured 3D representations + native PBR meshes | Local GPU ~24 GB+ VRAM recommended |
| **Tencent Hunyuan3D (v2.1 / 3.x)** | Open-weights / Hosted | Text / Image | Strong text/image-to-3D geometry & texture consistency | Check community license geographic terms |
| **Tripo (P-Series / v3.0)** | Hosted + API | Text / Image | Fast pipeline, API automation, **Smart Mesh quad topology** | Ideal for production rigging & LODs |
| **Meshy (v6 / v7)** | Hosted + API | Text / Image | Faithful silhouette matching, multi-pass PBR (up to 8K), auto-retopology | All-round studio suite |
| **Hyper3D Rodin (Gen-2)** | Hosted + API | Text / Multi-view Image | Film-grade detail & complex hard-surface assets | Best for hero showcase props |
| **Google Flow / AI Video Gen** | Hosted | Text / Image | Talking avatar / animated hero intro clips | Pair with web 3D portfolios (see [3d-portfolio-and-storytelling.md](./3d-portfolio-and-storytelling.md)) |

*Never claim an external AI 3D API, key, or local GPU weight is installed in the user's environment without verifying first.*

---

## 2. Production 9-Stage AI-to-Web Pipeline

```text
TEXT / IMAGE / MULTI-VIEW INPUT
  -> NEURAL GENERATION (TRELLIS / Hunyuan3D / Tripo / Meshy / Rodin)
  -> WATERTIGHT CLEANUP & DECIMATION
  -> RETOPOLOGY (Quad-dominant for rigging/subdiv, Triangle-optimized for static LODs)
  -> UV UNWRAP & PBR MAP BAKING (Albedo, Normal, Roughness, Metalness, AO)
  -> RIGGING & SKIN WEIGHTS (Optional: Mixamo / VRM humanoid naming)
  -> COMPRESSION (gltf-transform: Draco or Meshopt + KTX2 ETC1S/UASTC)
  -> EXPORT (.glb for Web/Android + .usdz for iOS Quick Look)
  -> ENGINE INTEGRATION + MULTI-ANGLE QA
```

### Topology & Retopology Checklist (Required Before Production)
1. **Geometry Integrity**: Watertight, no non-manifold edges, inverted normals, or floating disconnected shards.
2. **Quad vs Triangle Strategy**: Choose **quad-dominant topology** (`5k–25k quads`) for deformable characters/subdivision; choose **optimized triangles** for static props/LODs.
3. **Polygon Budget**: Hero prop ≤ `50k–100k` tris (desktop), ≤ `15k–30k` tris (mobile); background props ≤ `5k` tris.
4. **UVs & PBR Channels**: Non-overlapping UVs for baked maps; cap texture resolution (`1024px–2048px` web hero, `512px` minor props).
5. **Scale & Pivot**: `1 unit = 1 meter`, pivot at base (`y = 0`) or center, transforms applied/frozen.
6. **Payload Target**: `< 2–4 MB` per hero `.glb` after Draco/Meshopt + KTX2 compression.
