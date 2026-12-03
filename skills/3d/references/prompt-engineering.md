# 3D Visual, Shader & Asset Prompt Engineering

## 1. Translating Creative Briefs into Technical Specs

Before generating an image, 3D asset, or shader, decompose the visual goal into 6 concrete axes:

| Axis | Specify Explicitly | Example |
| :--- | :--- | :--- |
| **Subject & Silhouette** | Primary form, proportions, scale | Minimalist anodized aluminum smart speaker, chamfered top edge, perforated acoustic grille |
| **Material & Surface** | Roughness, metalness, micro-detail, wear | Brushed gunmetal (`roughness: 0.35`, `metalness: 0.85`), matte silicone base |
| **Lighting Rig** | Key/fill/rim direction, color temp, mood | Soft overhead studio softbox + cool cyan rim light (`5600K` key, `8000K` rim) |
| **Camera & Lens** | Focal length, angle, DOF, framing | `50mm` equivalent, 3/4 hero angle, subtle shallow depth of field, rule-of-thirds |
| **Environment & Grounding** | Backdrop, contact shadows, reflections | Dark slate seamless cyclorama (`#0b0d12`), soft contact shadow |
| **Render Style** | Photorealistic PBR, stylized cel, clay, wireframe | Photorealistic commercial studio render, ACES Filmic tone mapping |

---

## 2. Prompt Templates by Mode

### Mode A — Photorealistic 3D Product Render (Image / Blender)
> Studio product visualization of `[SUBJECT]`, crafted from `[MATERIALS]`, resting on `[SURFACE]` with soft contact shadows. Lit by a diffused overhead key light and crisp `[COLOR]` rim light to highlight chamfered edges. Shot on an `85mm` lens at a 3/4 hero angle, clean `[BACKDROP]` background, physically accurate reflections, high micro-surface detail, no text or watermarks.

### Mode A/C — AI Image-to-3D Prep Prompt
When generating a reference image intended for downstream **Image-to-3D** (Tripo / Meshy / Rodin / Hunyuan3D):
> Single isolated `[SUBJECT]` in a neutral A-pose or 3/4 orthographic-friendly view, solid uniform `#808080` neutral background, even diffuse studio lighting with **no harsh cast shadows**, **no depth-of-field blur**, **no cropped edges**, clear silhouette and clean surface separation.

### Mode B/C — Custom Shader / Procedural Brief
Specify uniforms, mathematical behavior, and performance target:
> Fragment/vertex shader for `[EFFECT]` using `[noise/SDF/Fresnel/refraction]`, driven by `uTime` and normalized `uPointer`, bounded to `[N]` octaves/raymarch steps for 60 FPS desktop and reduced-step mobile fallback.
