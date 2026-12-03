# AI 3D Asset Generation & Inspection Pipeline

## 1. Verified Ecosystem Landscape

| Tool / Model | Input | Typical Output | Primary Use Case |
| :--- | :--- | :--- | :--- |
| **Meshy / Tripo** | Text or Image | `.glb` / `.fbx` + PBR maps | Rapid hero/prop prototyping with auto-retopology options |
| **Hyper3D Rodin** | Text or Multi-view Image | High-detail `.glb` + PBR | Clean hard-surface & character base meshes |
| **Hunyuan3D / TRELLIS** | Image / Text (open-weights or hosted) | Textured mesh / 3D Gaussian / `.glb` | Research & controllable image-to-3D pipelines |
| **2D Image Gen (`image_generator` / Imagen)** | Text | PNG / WebP | Concept art, textures, HDRI-style backdrops, static 3D-look artwork |

*Never claim an external AI 3D API or tool is configured in the user's environment without verifying credentials or MCP/CLI availability.*

---

## 2. Mandatory 9-Stage Asset Pipeline

```text
TEXT / IMAGE INPUT
  -> GENERATION
  -> MODEL INSPECTION
  -> TOPOLOGY VALIDATION
  -> MATERIAL PROCESSING
  -> RIGGING (IF REQUIRED)
  -> OPTIMIZATION (Draco / KTX2 / LOD)
  -> EXPORT (.glb)
  -> APPLICATION INTEGRATION
```

### Inspection Checklist (Required Before Marking Production-Ready)
1. **Geometry Integrity**: No non-manifold edges, inverted face normals, or floating disconnected shards.
2. **Polygon Budget**: Hero prop ≤ 50k–100k tris (desktop), ≤ 15k–30k tris (mobile); background props ≤ 5k tris.
3. **UV Coordinates**: Non-overlapping UVs for baked AO/lightmaps; no stretched texels on primary faces.
4. **Texture Dimensions**: Power-of-two (`1024x1024` or `2048x2048` max for web hero; `512x512` for small props), compressed to KTX2/Basis or WebP.
5. **Scale & Pivot**: `1 unit = 1 meter`, pivot centered at base (`y = 0`) or geometric center as appropriate, transforms frozen.
6. **File Size**: Target `< 3 MB` per hero `.glb` (with Draco + compressed textures) for fast initial web load.
7. **Rig Compatibility**: Humanoid rigs follow standard bone naming (e.g., Mixamo/VRM) with clean skin weights if animated.
