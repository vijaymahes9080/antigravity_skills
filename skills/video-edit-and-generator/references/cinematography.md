# Cinematography, Framing, Aspect Ratios & Safe Margins

## 1. Standard Aspect Ratios & Resolutions

| Format | Aspect Ratio | Standard Resolution | 4K Resolution | Primary Platforms |
|---|---|---|---|---|
| **Landscape** | `16:9` | `1920x1080` | `3840x2160` | YouTube, LinkedIn, Web, Presentations |
| **Vertical** | `9:16` | `1080x1920` | `2160x3840` | TikTok, Instagram Reels, YouTube Shorts |
| **Square** | `1:1` | `1080x1080` | `2160x2160` | LinkedIn Feed, Instagram Feed |
| **Portrait** | `4:5` | `1080x1350` | — | Instagram / LinkedIn Mobile Feed |
| **CinemaScope** | `21:9` / `2.39:1` | `1920x804` / `2560x1080` | `3840x1606` | AI Cinematic Films, Trailers |

## 2. Safe Margins (Critical for Subtitles & UI Overlays)

- **16:9 Landscape:** Keep essential text/logos inside **90% Action Safe** (`5%` inset) and **80% Title Safe** (`10%` inset).
- **9:16 Vertical (Reels / TikTok / Shorts):**
  - **Top 14% (`~270px` at 1080x1920):** Reserved for platform status bar, search, and account header.
  - **Bottom 20–25% (`~380–480px`):** Reserved for captions, username, description, and audio ticker.
  - **Right 15% (`~160px`):** Reserved for Like / Comment / Share / Save buttons.
  - **Safe Center Zone:** Place primary subtitles at `y = 65%–75%` from top, centered, with max line width `≤ 80%` of frame width.

## 3. Shot Composition & Visual Continuity

- **Shot Types:** Extreme Wide (EWS), Wide (WS), Medium (MS), Close-Up (CU), Extreme Close-Up (ECU), Over-the-Shoulder (OTS), Screen/UI Macro.
- **180-Degree Rule & Eye-Line Match:** Maintain consistent screen direction across consecutive cuts.
- **Reframing 16:9 → 9:16:** Never blindly center-crop if the subject is off-center. Track subject bounding box or pan-and-scan per scene (`crop=ih*9/16:ih:x_expr:0,scale=1080:1920`).
- **Frame Rate Consistency:** Standardize on `24 fps` (cinematic), `30 fps` (web/social/explainer), or `60 fps` (software tutorials/UI motion). Always conform mixed-fps source clips before concatenation.
