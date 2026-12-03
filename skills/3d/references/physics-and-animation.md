# Physics & Animation Systems

## 1. Physics Engine Selection

| Engine | Best For | Integration | Notes |
| :--- | :--- | :--- | :--- |
| **Rapier (`@dimforge/rapier3d-compat`)** | Production rigid-body, raycasting, joints, character controllers | `@react-three/rapier` or vanilla WASM | Fast, deterministic, small WASM bundle |
| **Cannon-es** | Simple prototypes, lightweight rigid bodies | Vanilla Three.js | Pure JS; slower on high body counts |
| **Custom Analytical / Verlet** | Cloth ribbons, spring chains, particle swarms | `useFrame` / Compute shader | Zero physics-engine overhead when full collision is unnecessary |

### Rapier Golden Rules
1. Match visual mesh scale and collider dimensions (`CuboidCollider`, `BallCollider`, `HullCollider`) — avoid `trimesh` colliders on dynamic bodies.
2. Step physics at a fixed timestep (e.g., `1/60`) with clamped `delta` so simulation never explodes after tab backgrounding.
3. Keep `RigidBody` transforms driven by physics; apply impulses/forces rather than teleporting `position` every frame unless `kinematicPosition` is used.

---

## 2. Animation Architecture

### Choosing the Right Animation System
- **Scroll-driven & choreographed timelines**: GSAP (`gsap` + `ScrollTrigger`) mutating a plain state/proxy object or Three.js `Object3D` refs.
- **UI-driven physical springs** (hover lift, drawer/panel, snap-back): `@react-spring/three` or frame-rate-independent damping (`THREE.MathUtils.damp`).
- **Character / rigged `.glb` animations**: Three.js `AnimationMixer` + `crossFadeTo(nextAction, 0.3, true)` for smooth state blending.
- **Facial / organic shape interpolation**: Morph targets (`mesh.morphTargetInfluences[index]`).

### Reduced Motion Compliance
Always read `window.matchMedia('(prefers-reduced-motion: reduce)')` (and expose an explicit user toggle):
- Replace continuous camera sweeps, parallax, and particle turbulence with subtle cross-fades or static keyframe poses.
- Never disable functional state changes (e.g., switching product color or camera preset still works, just with instant or gentle fade instead of aggressive motion).
