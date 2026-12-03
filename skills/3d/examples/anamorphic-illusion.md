# Example: Interactive Anamorphic Optical Illusion (Mode C)

**Goal**: A 3D sculpture of scattered floating blocks that aligns into a crisp geometric emblem **only** from a specific sweet-spot camera angle, while allowing users to orbit freely to see the 3D dispersion.

## 1. Illusion Specification (6-Step Protocol)
1. **Visual Principle**: Perspective ray-scaling (anamorphic projection). Each fragment is placed at a distinct depth $d_i$ along the ray from the sweet-spot camera $C_{\text{sweet}}$ through its target 2D emblem coordinate, and scaled by $d_i / d_{\text{ref}}$ so its projected screen-space size and position match the unified emblem.
2. **Camera & Geometry**: `PerspectiveCamera(fov = 45)`, sweet spot at `C_sweet = (0, 1.5, 6.0)` looking at `(0, 1.5, 0)`. Reference plane at $z = 0$ ($d_{\text{ref}} = 6.0$).
3. **Rendering Technique**: Standard PBR (`MeshStandardMaterial`) with subtle rim lighting; no screen-space hack needed because the illusion is purely geometric-projective.
4. **Multi-Angle Verification**: Test at `C_sweet` (emblem aligned) and at `(+4.5, 2.8, 3.0)` (true 3D scattered depth revealed).
5. **Limitations**: Illusion holds only within ~1–2° of `C_sweet` and requires matching FOV (`45°`). Dynamic shadows on a floor plane can betray the depth dispersion; use soft ambient/contact shadow or disable floor shadow casting.

## 2. Anamorphic Placement Generator (`src/scene/anamorphicLayout.ts`)
```ts
import * as THREE from 'three';

export interface FragmentSpec {
  id: number;
  position: [number, number, number];
  scale: [number, number, number];
  color: string;
}

export function generateAnamorphicFragments(
  gridCoords: Array<[number, number]>,
  sweetSpot: THREE.Vector3,
  refPlaneZ: number,
  seedRng: () => number
): FragmentSpec[] {
  const refDistance = Math.abs(sweetSpot.z - refPlaneZ);

  return gridCoords.map(([x, y], index) => {
    const targetPoint = new THREE.Vector3(x, y, refPlaneZ);
    const rayDir = targetPoint.clone().sub(sweetSpot).normalize();

    // Distribute depth between 0.55x and 1.65x of reference distance
    const depthFactor = 0.55 + seedRng() * 1.1;
    const actualDist = refDistance * depthFactor;
    const worldPos = sweetSpot.clone().add(rayDir.multiplyScalar(actualDist));

    // Scale proportionally so screen-space footprint at sweetSpot is invariant
    const baseSize = 0.18;
    const s = baseSize * depthFactor;

    return {
      id: index,
      position: [worldPos.x, worldPos.y, worldPos.z],
      scale: [s, s, s * (0.6 + seedRng() * 1.4)],
      color: index % 2 === 0 ? '#38bdf8' : '#f8fafc',
    };
  });
}
```

## 3. Required Interactive Controls
- **"Align Sweet Spot"** button: smoothly animates (or snaps under `reducedMotion`) the camera back to `C_sweet`.
- **"Reveal 3D Depth"** button: orbits camera `40°` off-axis to demonstrate the true spatial dispersion.
- **Alignment Indicator**: Computes `angleDeg = cameraDirection.angleTo(sweetSpotDirection) * (180 / Math.PI)` and displays live alignment feedback (`"Aligned (0.2°)"` vs `"Off-axis (34.5°)"`).
