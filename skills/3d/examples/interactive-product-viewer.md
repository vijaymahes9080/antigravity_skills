# Example: Interactive 3D Product Viewer (Mode B)

**Goal**: Modular React Three Fiber product configurator with PBR finish switching, studio lighting, camera presets, keyboard accessibility, and WebGL fallback.

## 1. State Store (`src/state/useConfiguratorStore.ts`)
```ts
import { create } from 'zustand';

export type FinishId = 'titanium' | 'obsidian' | 'copper';
export type CameraPreset = 'hero' | 'detail' | 'top';

interface ConfiguratorState {
  finish: FinishId;
  cameraPreset: CameraPreset;
  reducedMotion: boolean;
  setFinish: (finish: FinishId) => void;
  setCameraPreset: (preset: CameraPreset) => void;
  setReducedMotion: (reduced: boolean) => void;
}

export const FINISH_SPECS: Record<FinishId, { label: string; color: string; metalness: number; roughness: number }> = {
  titanium: { label: 'Brushed Titanium', color: '#b4bcc4', metalness: 0.88, roughness: 0.28 },
  obsidian: { label: 'Matte Obsidian', color: '#1b1e24', metalness: 0.25, roughness: 0.62 },
  copper: { label: 'Anodized Copper', color: '#c47451', metalness: 0.92, roughness: 0.22 },
};

export const useConfiguratorStore = create<ConfiguratorState>((set) => ({
  finish: 'titanium',
  cameraPreset: 'hero',
  reducedMotion: typeof window !== 'undefined' && window.matchMedia('(prefers-reduced-motion: reduce)').matches,
  setFinish: (finish) => set({ finish }),
  setCameraPreset: (cameraPreset) => set({ cameraPreset }),
  setReducedMotion: (reducedMotion) => set({ reducedMotion }),
}));
```

## 2. Camera Rig (`src/scene/CameraRig.tsx`)
```tsx
import { useRef } from 'react';
import { useFrame, useThree } from '@react-three/fiber';
import { OrbitControls } from '@react-three/drei';
import * as THREE from 'three';
import type { OrbitControls as OrbitControlsImpl } from 'three-stdlib';
import { useConfiguratorStore, type CameraPreset } from '../state/useConfiguratorStore';

const PRESETS: Record<CameraPreset, { pos: [number, number, number]; target: [number, number, number] }> = {
  hero: { pos: [2.6, 1.6, 3.2], target: [0, 0.4, 0] },
  detail: { pos: [1.1, 0.9, 1.4], target: [0, 0.55, 0] },
  top: { pos: [0.01, 3.6, 0.2], target: [0, 0.2, 0] },
};

export function CameraRig() {
  const controlsRef = useRef<OrbitControlsImpl>(null);
  const { camera } = useThree();
  const preset = useConfiguratorStore((s) => s.cameraPreset);
  const reducedMotion = useConfiguratorStore((s) => s.reducedMotion);
  const targetPos = useRef(new THREE.Vector3(...PRESETS.hero.pos));
  const targetLook = useRef(new THREE.Vector3(...PRESETS.hero.target));

  useFrame((_, rawDelta) => {
    const delta = Math.min(rawDelta, 0.1);
    const { pos, target } = PRESETS[preset];
    targetPos.current.set(...pos);
    targetLook.current.set(...target);

    if (reducedMotion) {
      camera.position.copy(targetPos.current);
      controlsRef.current?.target.copy(targetLook.current);
    } else {
      camera.position.lerp(targetPos.current, 1 - Math.exp(-5 * delta));
      controlsRef.current?.target.lerp(targetLook.current, 1 - Math.exp(-5 * delta));
    }
    controlsRef.current?.update();
  });

  return (
    <OrbitControls
      ref={controlsRef}
      enableDamping={!reducedMotion}
      minDistance={1.2}
      maxDistance={6.5}
      maxPolarAngle={Math.PI / 2 - 0.05}
    />
  );
}
```

## 3. Verification Checklist
- Every finish button updates both material properties and an `aria-live="polite"` status region.
- Keyboard `Tab` reaches all finish & camera preset buttons with visible focus rings.
- WebGL context loss renders a static fallback render + recovery button.
