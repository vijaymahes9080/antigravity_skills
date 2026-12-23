# AI Video Generation Workflows, Provenance & Consent

## 1. Capability & Hardware Gate

Before invoking any AI video generation workflow:
1. Check `scripts/env_check.py` output for GPU vendor, VRAM, and ComfyUI server reachability (`http://127.0.0.1:8188`).
2. **Never assume** a GPU, ComfyUI instance, or cloud API key exists.
3. If neither local GPU (`>= 8 GB` VRAM) nor configured cloud API credentials exist, **halt AI diffusion** and route to:
   - Procedural motion graphics (Remotion / HyperFrames / FFmpeg), OR
   - User-supplied footage / stock assets, AND document the hardware/credential limitation honestly.

## 2. Local ComfyUI Model Selection

| Model | Use Case | Min VRAM (Practical) | License Notes |
|---|---|---|---|
| **Wan 2.1 / 2.2 (1.3B)** | Fast T2V / I2V drafts | 8–12 GB VRAM | Model-specific open-weights license |
| **Wan 2.1 / 2.2 (14B FP8)** | High-realism T2V / I2V | 16–24+ GB VRAM | Model-specific open-weights license |
| **LTX-Video** | Fast temporal-consistent T2V/I2V | 8–16 GB VRAM | Lightricks open model terms |
| **AnimateDiff (SD1.5/SDXL)** | Stylized / LoRA / ControlNet video | 8–12 GB VRAM | Inherits base checkpoint license |

## 3. Character & Scene Consistency Protocol
- Lock `seed`, `aspect_ratio`, `style_keywords`, and **Character Anchor Prompts** in `project-manifest.json` under `generation_config`.
- Use **Image-to-Video (I2V)** from a consistent keyframe image rather than pure Text-to-Video whenever character identity must persist across multiple scenes.
- For **Scene Extension**, extract the final clean frame (`ffmpeg -sseof -0.1 -i clip.mp4 -frames:v 1 last.png`) and feed it as the I2V starting frame for the next segment.

## 4. C2PA Content Provenance & Likeness Consent (2026–2040 Standards)
- **Verify & Preserve Provenance**: When ingesting or publishing synthetic media, inspect Content Credentials (`c2patool <media> --info` if installed) and avoid stripping source provenance sidecars silently. Remember that lossy FFmpeg re-encodes invalidate embedded C2PA JUMBF signatures—re-sign the final master or declare synthetic origin in platform metadata (`is_synthetic: true` in `project-manifest.json`).
- **Biometric & Likeness Consent**: Require explicit user confirmation before generating lip-sync avatars, face swaps, or cloned voiceovers modeled on real individuals.
- **No Unlicensed Audio Stems**: Default to licensed libraries or synthesized ambient beds rather than scraping copyrighted music tracks.
