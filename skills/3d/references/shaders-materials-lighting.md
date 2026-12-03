# Shaders, Materials & Lighting (GLSL / WGSL / PBR)

## 1. Choosing the Material Model

| Visual Goal | Material Model | Key Parameters |
| :--- | :--- | :--- |
| Photorealistic metal, plastic, wood, stone | `MeshStandardMaterial` (PBR) | `metalness`, `roughness`, `normalMap`, `aoMap`, `envMapIntensity` |
| Car paint, lacquer, glass, gemstones, skin | `MeshPhysicalMaterial` | `clearcoat`, `clearcoatRoughness`, `transmission`, `ior` (1.45–1.52), `thickness`, `sheen` |
| Cel-shaded / anime / graphic illustration | `MeshToonMaterial` or custom ramp shader | `gradientMap` (`NearestFilter`), crisp rim light |
| Liquid distortion, holograms, SDFs, moiré | `ShaderMaterial` (GLSL) or TSL (WebGPU) | Custom vertex displacement + fragment Fresnel/noise |

---

## 2. Lighting Architecture (3-Point + IBL)

1. **Image-Based Lighting (IBL)**: Load a lightweight HDRI/EXR environment (`PMREMGenerator`) for realistic reflections and ambient fill. Set `scene.environmentIntensity` (`0.6`–`1.2`) separately from `scene.background`.
2. **Key Light**: `DirectionalLight` with soft shadows (`PCFSoftShadowMap`, `2048x2048` or `1024x1024` on mobile), warm or neutral tint.
3. **Fill Light**: Lower-intensity cool/neutral directional or hemisphere light to lift harsh shadows without flattening contrast.
4. **Rim / Back Light**: Positioned behind the subject to separate silhouette from the background.
5. **Contact Shadows**: Anchor grounded objects with soft contact shadows so they never appear to float.

---

## 3. Essential GLSL Building Blocks

### Fresnel Rim Glow
```glsl
vec3 viewDir = normalize(vViewPosition);
float fresnel = pow(1.0 - max(dot(normalize(vNormal), viewDir), 0.0), 3.0);
```

### Smooth Value / Simplex Noise Displacement
- Compute displaced positions along `normal` in the vertex shader, and **recompute perturbed normals** (via finite differences or analytical derivatives) if lighting depends on surface curvature.
- Pass `uTime`, `uPointer` (normalized `[-1, 1]`), and `uResolution` as uniforms.

### Transparency & Blending Rules
- Keep `transparent: false` whenever possible for proper depth sorting.
- For additive energy/particles, use `blending: THREE.AdditiveBlending` with `depthWrite: false`.
- For refractive glass (`MeshPhysicalMaterial` with `transmission > 0`), ensure opaque background objects exist in the scene so transmission has something to refract.
