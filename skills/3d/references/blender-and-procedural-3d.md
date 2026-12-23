# Blender, Geometry Nodes, `bpy` & MCP Automation Pipeline

## 1. Blender Technical Artist Workflow

### Headless / Scripted Blender (`bpy`)
- Verify `blender --version` on the host before invoking `bpy` scripts; never assume Blender is installed.
- Apply transforms (`bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)`) before exporting so web engines receive unit scale (`1.0`).
- Use **Cycles** for photorealistic offline renders and **EEVEE** for fast look-dev.
- Export web-ready assets as **glTF 2.0 (`.glb`)** with `+Y` Up, normals/tangents exported, unused orphans purged (`bpy.ops.outliner.orphans_purge()`).
- **Portfolio Breakdown Export**: For hero models and isometric dioramas, render or export matching **Final PBR**, **Clay**, and **Wireframe** passes so web portfolios can offer an interactive breakdown toggle.

### Geometry Nodes & Parametric Modeling (`bpy` / `nodebpy`)
- Expose top-level node group inputs (width, height, seed, bevel radius, scatter density) so variations stay non-destructive.
- Use concise node-builder wrappers (e.g., `nodebpy`) when generating complex Geometry Node graphs programmatically to avoid raw `bpy` verbosity and version drift.
- Realize instances before exporting to `.glb` (`Realize Instances`), or export instance transform JSON for `InstancedMesh` in Three.js.

---

## 2. Blender MCP Agentic Automation Loop

When a Blender MCP server is available in the environment:
1. **Architecture**: MCP client (`stdio`) → Blender MCP server → TCP socket add-on (or headless CLI subprocess) → running Blender `bpy` / `BMesh` runtime.
2. **Runtime API Querying**: Inspect the *installed* Blender version's exact enums, arguments, and socket types before writing node/modifier code to eliminate version hallucinations.
3. **Closed-Loop Self-Verification**: Execute `bpy` script → read traceback/console logs → capture viewport snapshot or bounding-box metrics → fix & re-run iteratively.
4. **Security Hygiene**: Because MCP executes arbitrary local Python inside Blender, run untrusted scripts only in isolated workspaces/VMs.

---

## 3. Deterministic Procedural Generation (TypeScript / GLSL)

Always use a **seedable PRNG** (never `Math.random()`) so scenes are reproducible across reloads and visual QA:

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
- **Cities & Isometric Dioramas**: Grid or Voronoi parcel subdivision → deterministic lot extrusion → `InstancedMesh` per material archetype → instance color/attribute variation.
- **Terrain & Landscapes**: Layered Simplex/FBM noise on subdivided `PlaneGeometry` → `computeVertexNormals()` → slope/elevation-based triplanar or vertex-color shading.
- **Parametric Surfaces & Abstract Art**: Evaluate $(x(u,v), y(u,v), z(u,v))$ (torus knots, Möbius strips, superellipsoids, Lorenz attractors) into typed `Float32Array` `BufferAttribute`s.
- **3D Typography**: `TextGeometry` with bevels or crisp MSDF text (`troika-three-text`) for low-poly 3D UI labels.
