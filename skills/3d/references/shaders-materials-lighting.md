# Shaders, Raymarching, SDFs, Materials & Lighting (TSL / WGSL / GLSL / PBR)

## 1. Choosing the Material Model

| Visual Goal | Material Model | Key Parameters |
| :--- | :--- | :--- |
| Photorealistic metal, plastic, wood, stone | `MeshStandardMaterial` / `MeshStandardNodeMaterial` | `metalness`, `roughness`, `normalMap`, `aoMap`, `envMapIntensity` |
| Car paint, lacquer, glass, gemstones, skin | `MeshPhysicalMaterial` / `MeshPhysicalNodeMaterial` | `clearcoat`, `clearcoatRoughness`, `transmission`, `ior` (1.45–1.52), `thickness`, `sheen` |
| Cel-shaded / anime / graphic illustration | `MeshToonMaterial` or custom ramp shader | `gradientMap` (`NearestFilter`), crisp rim light |
| Wireframe / Clay portfolio breakdown | Toggle override material (`#e2e8f0` matte / `wireframe: true`) | Great for proving modeling & topology mastery |
| Liquid, holograms, SDFs, caustics, moiré | **TSL Node Material** (portable WGSL + GLSL) or `ShaderMaterial` | Custom vertex displacement + fragment Fresnel/raymarch/noise |

---

## 2. Lighting Architecture (3-Point + IBL)

1. **Image-Based Lighting (IBL)**: Lightweight HDRI/EXR environment (`PMREMGenerator`) for realistic reflections and ambient fill. Tune `scene.environmentIntensity` (`0.6`–`1.2`) separately from `scene.background`.
2. **Key Light**: `DirectionalLight` with soft shadows (`PCFSoftShadowMap`, `2048x2048` desktop / `1024x1024` mobile).
3. **Fill Light**: Lower-intensity cool/neutral directional or hemisphere light to lift harsh shadows without flattening contrast.
4. **Rim / Back Light**: Behind the subject to separate silhouette from the background.
5. **Contact Shadows**: Anchor grounded objects and isometric dioramas so nothing floats.

---

## 3. TSL Raymarching, SDFs & Volumetric Water / Caustics

### Object-Space Raymarching Architecture
Instead of rasterizing high-poly geometry, evaluate pixels on a bounding box using object-space rays (`modelWorldMatrixInverse`) and TSL `Loop`:
```ts
import { float, Fn, Loop } from 'three/tsl';

const raymarchNode = Fn(() => {
  const totalDist = float(0.0).toVar();
  const hit = float(0.0).toVar();

  Loop({ start: 0, end: 64, condition: '<' }, () => {
    // Evaluate scene SDF (primitives + smin smooth blends + fBm/Worley displacement)
    // Advance totalDist by safe step; mark hit when < epsilon
  });

  return hit;
});
```

### Procedural Noise, Compute & Volumetric Effects
- **TSL Compute & Ping-Pong Buffers**: For GPU particle advection, fluid grids, or parallel splat key generation, pair two `StorageBufferNode` instances (read-current, write-next) and swap uniforms per frame rather than mutating a single buffer concurrently across workgroups (`[64, 1, 1]`).
- **SDF Smooth Union (`smin`) & Lipschitz Bounds**: Blend organic primitives smoothly on the GPU, but when layering high-frequency fBm displacement onto an SDF, the gradient exceeds `1.0`—multiply step distance by a `0.5`–`0.75` safety factor inside the raymarch `Loop` to avoid thin-wall tunneling and banding.
- **fBm & Worley/Voronoi Noise**: Drive terrain displacement, animated water ripples, and web-like caustic networks.
- **Beer-Lambert Absorption**: Attenuate light exponentially with water/medium depth (`exp(-absorption * depth)`) for convincing underwater scattering and light shafts.
- **Projected / Analytical Caustics**: Layer counter-scrolling Voronoi/Simplex patterns or refraction-intersected SDF projections onto submerged surfaces.
- **Color-Management Hygiene**: Use `THREE.AgXToneMapping` or `THREE.ACESFilmicToneMapping` for beauty renders, but keep offscreen data/ID/normal render targets at `NoToneMapping` + `LinearSRGBColorSpace` so screen-space post-processing and USD/MaterialX parity checks read exact physical values.

---

## 4. Essential GLSL Building Blocks

### Fresnel Rim Glow
```glsl
vec3 viewDir = normalize(vViewPosition);
float fresnel = pow(1.0 - max(dot(normalize(vNormal), viewDir), 0.0), 3.0);
```

### Transparency & Blending Rules
- Keep `transparent: false` whenever possible for accurate depth sorting.
- Additive energy/particles: `blending: THREE.AdditiveBlending`, `depthWrite: false`.
- Refractive glass (`transmission > 0`): ensure opaque background objects exist so transmission has content to refract.
- Recompute perturbed normals (finite differences or analytical derivatives) whenever vertex shaders displace along `normal`.
