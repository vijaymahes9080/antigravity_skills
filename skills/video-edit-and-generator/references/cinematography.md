# Cinematography, Framing, Color Pipelines & Sync Hygiene

## 1. Standard Aspect Ratios & Resolutions

| Format | Aspect Ratio | Standard Resolution | 4K Resolution | Primary Platforms |
|---|---|---|---|---|
| **Landscape** | `16:9` | `1920x1080` | `3840x2160` | YouTube, LinkedIn, Web, Presentations |
| **Vertical** | `9:16` | `1080x1920` | `2160x3840` | TikTok, Instagram Reels, YouTube Shorts |
| **Square** | `1:1` | `1080x1080` | `2160x2160` | LinkedIn Feed, Instagram Feed |
| **Portrait** | `4:5` | `1080x1350` | — | Instagram / LinkedIn Mobile Feed |
| **CinemaScope** | `21:9` / `2.39:1` | `1920x804` / `2560x1080` | `3840x1606` | AI Cinematic Films, Trailers |

## 2. Safe Margins (Critical for Subtitles & UI Overlays)

- **16:9 Landscape**: Keep essential text/logos inside **90% Action Safe** (`5%` inset) and **80% Title Safe** (`10%` inset).
- **9:16 Vertical (Reels / TikTok / Shorts)**:
  - **Top 14% (`~270px` at 1080x1920)**: Reserved for platform status bar, search, and account header.
  - **Bottom 20% (`~384px`)**: Reserved for captions, username, description, and audio ticker (`y <= 0.80`).
  - **Right 15% (`~160px`) & Left/Right `6–8%` Padding**: Reserved for Like / Comment / Share icons; enforce `x ∈ [0.06, 0.94]`.
  - **Safe Center Zone**: Place primary subtitles at `y = 65%–75%` from top, centered, with `<= 12` chars/line on bold display headlines (`fontSize >= 36`).

## 3. VFR-to-CFR Sync Drift Remediation
Mobile phone captures (iPhone HEVC), screen recordings, and OBS clips often use **Variable Frame Rate (VFR)**. Concatenating VFR sources or applying `xfade` causes progressive A/V lip-sync drift:
- **Detect VFR**: Check `media_inspector.py` (`r_frame_rate` vs `avg_frame_rate` mismatch or `ffprobe` packet PTS jitter).
- **Conform to Constant Frame Rate (CFR) Before Editing**:
  ```bash
  ffmpeg -i vfr_input.mp4 -fps_mode cfr -r 30 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1" -af "aresample=async=1:first_pts=0" -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a pcm_s16le cfr_mezzanine.mov
  ```

## 4. HDR (`PQ` / `HLG`) to SDR `Rec.709` Tone-Mapping
Compositing 2D SDR titles/graphics directly onto un-graded HDR phone footage (`bt2020` / `smpte2084` / `arib-std-b67`) yields washed-out gray skin tones or blown-out whites:
```bash
ffmpeg -i hdr_clip.mov -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p" -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:v libx264 -crf 18 sdr_rec709.mp4
```
- Always tag final SDR web masters explicitly with `-color_primaries bt709 -color_trc bt709 -colorspace bt709` so Chrome, Safari, and social transcoders match color identically.

## 5. Shot Composition & Reframing
- **Shot Types**: Extreme Wide (EWS), Wide (WS), Medium (MS), Close-Up (CU), Extreme Close-Up (ECU), Over-the-Shoulder (OTS), Screen/UI Macro.
- **180-Degree Rule & Eye-Line Match**: Maintain consistent screen direction across consecutive cuts.
- **Reframing 16:9 -> 9:16**: Track subject bounding box or pan-and-scan per scene (`crop=ih*9/16:ih:x_expr:0,scale=1080:1920`) rather than blind center-cropping off-center speakers.
