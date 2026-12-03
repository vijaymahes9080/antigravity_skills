# Web Performance & Accessibility (WCAG)

## 1. Performance Budgets by Device Tier

Use **60 FPS** (`16.6ms` frame budget) as a target on capable desktop/modern mobile devices, never an unconditional guarantee.

| Metric | Desktop High | Mobile / Low-End | Optimization Lever |
| :--- | :--- | :--- | :--- |
| **Draw Calls** | ≤ 100 | ≤ 40 | `InstancedMesh`, `mergeGeometries`, texture atlases |
| **Triangles** | ≤ 500k | ≤ 150k | Decimation, LOD (`THREE.LOD`), culling |
| **DPR** | `[1, 2]` | `[1, 1.5]` | Adaptive DPR (`PerformanceMonitor` in Drei) |
| **Textures** | ≤ 2048px, KTX2 | ≤ 1024px, KTX2 | `gltf-transform` / Basis Universal compression |
| **Shadow Map** | `2048x2048` | `1024x1024` or Contact Shadow | Disable real-time shadows on low-end tier |
| **Post-Processing** | Bloom/SMAA allowed | Disabled or minimal | Gate `EffectComposer` behind quality tier |

### Capability-Aware Rendering Paths
1. **Desktop High**: Full PBR, IBL, shadows, optional subtle bloom, `dpr={[1, 2]}`.
2. **Mobile / Reduced Effects**: Lower shadow resolution or baked contact shadows, `dpr={[1, 1.5]}`, no heavy post-processing.
3. **Non-WebGL / Failed Context**: Static high-res render + full HTML product/data specs.

---

## 2. Accessibility & Responsible Design (WCAG 2.2 AA)

1. **Keyboard Navigation**: Every 3D action (camera presets, variant selection, hotspot inspection, zoom/reset) must be reachable via `Tab` + `Enter`/`Space` or arrow keys in an HTML control bar.
2. **Screen Readers**:
   - Give `<canvas>` `role="img"` and a descriptive `aria-label` (or `aria-hidden="true"` when all info is mirrored in semantic HTML).
   - Announce state changes (e.g., `"Selected Matte Titanium finish"`) in a polite `aria-live="polite"` region.
3. **Reduced Motion (`prefers-reduced-motion: reduce`)**:
   - Stop auto-rotation, ambient floating, and aggressive scroll-jacking.
   - Provide instant or cross-fade camera transitions.
4. **Never Hide Essential Info**: Critical product specs, pricing, navigation, or telemetry numbers must live in accessible DOM text, never exclusively inside 3D textures or animations.
5. **Touch Targets & Contrast**: Minimum `44x44px` interactive controls and ≥ `4.5:1` text contrast over 3D backgrounds (use subtle backdrop blur/scrims).
