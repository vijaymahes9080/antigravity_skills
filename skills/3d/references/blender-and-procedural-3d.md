# Blender & Procedural 3D Generation

## 1. Blender Technical Artist Workflow

### Headless / Scripted Blender (`bpy`)
When automating Blender asset generation or rendering:
- Verify `blender --version` on the host before invoking `bpy` scripts; never assume Blender is installed.
- Apply transforms (`bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)`) before exporting so web engines receive unit scale (`1.0`).
- Use **Cycles** (GPU/CPU) for photorealistic offline renders and **EEVEE** for fast look-dev.
- Export web-ready assets as **glTF 2.0 (`.glb`)** with:
  - `+Y` Up enabled
  - Draco mesh compression enabled (when target app includes `DRACOLoader`)
  - Normals & tangents exported, unused materials/meshes purged (`bpy.ops.outliner.orphans_purge()`).

### Geometry Nodes & Parametric Modeling
- Expose top-level node group inputs (width, height, seed, bevel radius, density) so variations are non-destructive.
- Realize instances before exporting to `.glb` (`Realize Instances` node) or export instanced transforms as JSON for `InstancedMesh` in Three.js.

---

## 2. Deterministic Procedural Generation (TypeScript / GLSL)

Always use a **seedable PRNG** (never `Math.random()`) so scenes are reproducible across reloads and tests:

```ts
export function createSeededRng(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) | 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
```

### Procedural Patterns by Domain
- **Cities & Buildings**: Grid or Voronoi parcel subdivision -> deterministic lot extrusion -> `InstancedMesh` per material archetype (glass tower, podium, streetlamp, road tile) -> vertex-color or instance-attribute variation (`setColorAt`).
- **Terrain & Landscapes**: Layered Simplex/FBM noise on a subdivided `PlaneGeometry` -> compute vertex normals (`geometry.computeVertexNormals()`) -> slope/elevation-based triplanar or vertex-color shading.
- **Parametric Surfaces & Abstract Art**: Evaluate mathematical equations $(x(u,v), y(u,v), z(u,v))$ (torus knots, Möbius strips, superellipsoids, Lorenz attractors) into typed `Float32Array` `BufferAttribute`s with analytical or finite-difference normals.
- **3D Typography**: `TextGeometry` with bevels + `FontLoader` (typeface.json) or MSDF text (`troika-three-text`) for crisp, low-poly UI labels in 3D space.
