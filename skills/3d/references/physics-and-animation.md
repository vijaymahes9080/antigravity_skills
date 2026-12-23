# Physics (Rapier / Jolt) & Animation Systems

## 1. Physics Engine Selection

| Engine | Best For | Integration | Notes |
| :--- | :--- | :--- | :--- |
| **Rapier (`@dimforge/rapier3d-compat`)** | Production rigid bodies, raycasting, sensors, joints, character controllers | `@react-three/rapier` (R3F v8/v9 + React 18/19) or vanilla WASM | Fast, deterministic, compact WASM bundle |
| **Jolt Physics** | Heavy constraint solving (complex ragdolls, vehicle suspension, dense stacks) | WASM/JS ports via imperative loop | Superior multi-threaded stability for demanding simulations |
| **Cannon-es** | Quick lightweight prototypes | Vanilla Three.js | Pure JS; slower on high body counts |
| **Custom Analytical / Verlet** | Cloth ribbons, spring chains, particle swarms | `useFrame` / WebGPU compute shader | Zero physics-engine overhead when full collision is unnecessary |

### Rapier Production Golden Rules
1. **Collider Hierarchy (Fastest → Heaviest)**:
   - Always prefer **Primitives** (`cuboid`, `ball`, `capsule`) for dynamic objects.
   - Use **Convex Hulls** (`colliders="hull"`) only for moderately complex dynamic meshes.
   - Strictly reserve **`trimesh`** (`colliders="trimesh"`) for **static environment geometry** — never dynamic trimesh-to-trimesh.
   - Export invisible simplified proxy colliders from Blender for detailed architecture (stairs, furniture).
2. **Rigid Body Types**: `fixed` for static environment, `dynamic` sparingly for active objects, `kinematicPosition` / `kinematicVelocity` for code-driven platforms & controllers (never mutate dynamic body positions directly in `useFrame`).
3. **Never Sync Physics to React State**: Read translations/rotations imperatively via `useRef<RapierRigidBody>(null)` inside `useFrame` — zero `setState` on frames or collision callbacks.
4. **Fixed Timestep & Selective CCD**: Keep fixed timestep (e.g., `1/60`) with clamped `delta` instead of `vary` for determinism. Enable `ccd={true}` *only* on fast projectiles to prevent tunneling without taxing WASM CPU.
5. **Sleeping & Cleanup**: Let Rapier sleep resting bodies automatically (avoid tiny continuous forces). Unmount `<RigidBody>` cleanly so WASM memory is freed alongside disposed Three.js geometries/materials.

---

## 2. Animation Architecture

- **Scroll-driven & choreographed timelines**: GSAP (`gsap` + `ScrollTrigger`) mutating plain proxy objects or `Object3D` refs.
- **UI-driven physical springs** (hover lift, card flip, drawer/panel): `@react-spring/three` or `THREE.MathUtils.damp`.
- **Character / rigged `.glb` animations**: Three.js `AnimationMixer` + `crossFadeTo(nextAction, 0.3, true)`.
- **Facial / organic shapes**: Morph targets (`mesh.morphTargetInfluences[index]`).

### Reduced Motion Compliance
Always read `window.matchMedia('(prefers-reduced-motion: reduce)')` (plus optional user toggle):
- Replace continuous camera sweeps, parallax, wobble, and particle turbulence with subtle cross-fades or static keyframe poses.
- Preserve functional state changes (switching variants, camera presets, or flipping an ID card still works cleanly).
