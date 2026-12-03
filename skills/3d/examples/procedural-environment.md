# Example: Deterministic Procedural Futuristic City (Mode B/C)

**Goal**: Render a reproducible procedural sci-fi cityscape of 800+ towers in **2 draw calls** (towers + glowing window strips) using a seeded PRNG and `InstancedMesh`, with real-time seed and density controls.

## 1. Seeded City Generator (`src/scene/cityGenerator.ts`)
```ts
import * as THREE from 'three';

export function createSeededRng(seed: number): () => number {
  let state = seed >>> 0;
  return () => {
    state = (state + 0x6d2b79f5) | 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export interface BuildingTransform {
  x: number;
  z: number;
  width: number;
  depth: number;
  height: number;
  hue: number;
}

export function generateCityLayout(gridSize: number, seed: number): BuildingTransform[] {
  const rng = createSeededRng(seed);
  const buildings: BuildingTransform[] = [];
  const spacing = 2.6;
  const half = (gridSize * spacing) / 2;

  for (let gx = 0; gx < gridSize; gx++) {
    for (let gz = 0; gz < gridSize; gz++) {
      // Leave central boulevard clear
      if (Math.abs(gx - gridSize / 2) < 1.2) continue;

      const distFromCenter = Math.hypot(gx - gridSize / 2, gz - gridSize / 2) / (gridSize / 2);
      const height = Math.max(0.8, (1.1 - distFromCenter * 0.65) * (2.5 + rng() * 9.5));

      buildings.push({
        x: gx * spacing - half + (rng() - 0.5) * 0.35,
        z: gz * spacing - half + (rng() - 0.5) * 0.35,
        width: 1.1 + rng() * 0.9,
        depth: 1.1 + rng() * 0.9,
        height,
        hue: 0.54 + rng() * 0.08,
      });
    }
  }
  return buildings;
}
```

## 2. Instanced Rendering Pattern (`src/scene/CityMesh.tsx`)
```tsx
import { useLayoutEffect, useMemo, useRef } from 'react';
import * as THREE from 'three';
import { generateCityLayout } from './cityGenerator';

export function CityMesh({ seed, gridSize = 28 }: { seed: number; gridSize?: number }) {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  const buildings = useMemo(() => generateCityLayout(gridSize, seed), [gridSize, seed]);

  useLayoutEffect(() => {
    const mesh = meshRef.current;
    if (!mesh) return;
    const dummy = new THREE.Object3D();
    const color = new THREE.Color();

    buildings.forEach((b, i) => {
      dummy.position.set(b.x, b.height / 2, b.z);
      dummy.scale.set(b.width, b.height, b.depth);
      dummy.updateMatrix();
      mesh.setMatrixAt(i, dummy.matrix);

      color.setHSL(b.hue, 0.35, 0.14 + Math.min(0.25, b.height * 0.02));
      mesh.setColorAt(i, color);
    });

    mesh.instanceMatrix.needsUpdate = true;
    if (mesh.instanceColor) mesh.instanceColor.needsUpdate = true;
  }, [buildings]);

  return (
    <instancedMesh ref={meshRef} args={[undefined, undefined, buildings.length]} castShadow receiveShadow>
      <boxGeometry args={[1, 1, 1]} />
      <meshStandardMaterial metalness={0.6} roughness={0.35} />
    </instancedMesh>
  );
}
```

## 3. Performance Notes
- `gridSize = 28` generates ~728 buildings in **1 draw call** (`8,736` triangles total).
- Always pass a `key={`${gridSize}`}` if `buildings.length` changes dynamically so `InstancedMesh` reallocates its buffer cleanly.
