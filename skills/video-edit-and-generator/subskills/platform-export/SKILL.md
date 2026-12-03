---
name: platform-export
description: >-
  Multi-platform encoding and export profiles for YouTube, Instagram Reels,
  TikTok, LinkedIn, short-form reframing, thumbnail creation, and metadata.
---

# Platform Export, Thumbnails & Metadata

## Covered Capabilities
- YouTube, Instagram Reels, TikTok, and LinkedIn Video Exports
- Short-Form Content Generation (16:9 → 9:16 subject-centered crop)
- Thumbnail Creation (high-contrast frame grab + title overlay)
- Video Metadata & Compression/Encoding (`H.264 High@L4.2`, `yuv420p`, `+faststart`)

## Export Profiles

| Platform | Aspect | Resolution | FPS | Video Codec | Audio |
|---|---|---|---|---|---|
| **YouTube** | `16:9` | `1920x1080` / `3840x2160` | `24/30/60` | `libx264` CRF 18 (`yuv420p`) | AAC 192k, 48kHz, `-14 LUFS` |
| **Instagram Reels** | `9:16` | `1080x1920` | `30/60` | `libx264` CRF 19 (`yuv420p`) | AAC 192k, 48kHz, `-14 LUFS` |
| **TikTok** | `9:16` | `1080x1920` | `30/60` | `libx264` CRF 19 (`yuv420p`) | AAC 192k, 48kHz, `-14 LUFS` |
| **LinkedIn** | `16:9` / `1:1` | `1920x1080` / `1080x1080` | `30` | `libx264` CRF 19 (`yuv420p`) | AAC 192k, 48kHz, `-14 LUFS` |

Always include `-movflags +faststart` for web streaming and run `render_validator.py` on every exported variant.
