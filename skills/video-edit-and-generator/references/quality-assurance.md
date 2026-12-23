# Automated Quality Assurance (16-Point Gate & Visual Inspection)

Every rendered deliverable **must** pass `scripts/render_validator.py` (Checks 1–16) **and** undergo visual contact-sheet inspection before being marked complete. Never rely on exit codes alone, ignore `WARN` freeze indicators, or assume a render is valid without inspecting the actual output frames.

## 1. The 16-Point Validation Checklist

| # | Check | Method / Tool | Pass Criteria |
|---|---|---|---|
| 1 | **File Existence & Non-Zero Size** | `os.path.isfile` & `stat.st_size` | Exists and `size > 0` |
| 2 | **Video Codec** | `ffprobe` (`codec_name`) | Matches manifest (`h264`, `hevc`, `vp9`, `prores`) |
| 3 | **Audio Codec** | `ffprobe` (`codec_name`) | Matches manifest (`aac`, `opus`, `pcm_s16le`) when audio expected |
| 4 | **Resolution** | `ffprobe` (`width` x `height`) | Exact match to manifest `resolution` |
| 5 | **Frame Rate** | `ffprobe` (`r_frame_rate` / `avg_frame_rate`) | Within ±0.05 fps of manifest `fps` |
| 6 | **Duration** | `ffprobe` (`format.duration`) | Within ±0.5s (or ±2 frames) of manifest `duration_sec` |
| 7 | **Audio Presence** | `ffprobe` audio stream count | At least 1 audio stream (unless `--allow-silent` specified) |
| 8 | **A/V Synchronization** | `ffprobe` `start_time` & stream duration delta | `\|video_duration - audio_duration\| <= 0.25s` and `\|start_delta\| <= 0.1s` |
| 9 | **Black Frames** | FFmpeg `blackdetect=d=0.5:pix_th=0.10` | Zero unintended black segments `>= 0.5s` (`WARN` if detected) |
| 10 | **Frozen Frames** | FFmpeg `freezedetect=n=-45dB:d=2.0` | Tracks freeze segments `>= 2.0s` (total freeze ratio enforced in Check 16) |
| 11 | **Audio Clipping, Loudness & Silence** | FFmpeg `ebur128=peak=true,silencedetect=n=-50dB:d=1.5` | True peak `<= -0.5 dBTP`; Integrated LUFS within `target_lufs ± 2.5` (default `-14.0 LUFS`); silence `<= 35%`, no interior dead-air gap `>= 3.0s`, no flat/dead audio (`LRA < 0.4` at `< -18 LUFS`) |
| 12 | **Subtitle Timing** | `.srt`/`.ass` parser + duration check | Monotonic timestamps, no overlaps, `end <= video_duration`, CPS `<= 22` |
| 13 | **Missing Assets** | `project_validator.py` | Zero missing or zero-byte referenced assets |
| 14 | **Corrupted Frames** | `ffmpeg -v error -i <file> -f null -` | Exit code `0` and empty `stderr` error log |
| 15 | **Full-File Decoding** | Same full decode pass (`-f null -`) | Decodes 100% of frames without premature EOF or packet errors |
| 16 | **Motion Density & Visual Check** | Sampled RGB inter-frame `MAD` (`2 fps` if `<=120s`, else `1 fps`) + `freezedetect` ratio + optional `--contact-sheet` | `>= 15%` of sampled intervals show motion (`MAD >= 1.5`) AND `freezedetect` covers `<= 50%` of duration (`FAIL` unless `--allow-static` is explicitly passed for still-slide decks) |

**Missing FFmpeg Policy:** If `ffmpeg` is unavailable (even after PATH + WinGet/Chocolatey/Program Files resolution), Checks 9–11 and 14–16 are marked `FAIL (ffmpeg missing)` and `render_validator.py` returns `verdict: "REJECT"` (exit code `1`). Never emit `PASS` when FFmpeg QA filters were skipped.

---

## 2. Mandatory Visual Contact-Sheet Inspection Protocol

Automated container checks cannot see cropped letters or ugly sticker boxes. Generate a labeled contact sheet and inspect it (plus full-resolution frames at key text/title peaks) via `read_file`:

```powershell
python "C:\Users\vijay\.gemini\config\skills\video-edit-and-generator\scripts\render_validator.py" output.mp4 --contact-sheet reports/contact_sheet.png --report reports/video_quality_report.md
```

Verify every tile against these 5 visual criteria:
1. **Zero Horizontal Text Clipping:** Confirm the leftmost and rightmost glyphs of every headline, subtitle, and institutional credit sit cleanly inside horizontal safe margins (`x ∈ [0.06, 0.94]`, i.e. `6–8%` side padding). Headlines `> 12` characters at `fontSize >= 36` must wrap cleanly with `\n` or split across stacked lines.
2. **9:16 Vertical Safe Zones:** For `9:16` Shorts/Reels/TikTok exports (`1080x1920`), keep critical titles, logos, and QR/CTA cards out of the **top 14%** (`y < 0.14`, status bar) and **bottom 20%** (`y > 0.80`, platform caption/button chrome), maintaining `6–8%` left/right side margins.
3. **Typographic Hierarchy & Scrim Contrast:** Verify clear visual contrast between primary and secondary copy (two-tone color accents, distinct weights/sizes, ghost depth where appropriate) and legible drop shadows (`shadowColor` + `shadowBlur`) or dark scrims (`opacity >= 0.45`) over bright/particle layers.
4. **Logo & Poster Asset Compositing:** Confirm logos and cropped poster cards preserve original aspect ratio (`fit: "fit"`), avoid raw unstyled white-box stickers on dark backgrounds (use transparent PNGs, rounded `rectangle` masks with `border.width=0`, or separate rounded backing pills—never square `border` over `cornerRadius > 0` masks, which leaves dark corner gaps), and keep clean spacing between multi-logo groups. Also inspect frames `0–2` to verify no unintended `set_cover` opening flash.
5. **Side-by-Side Reference Parity:** When editing against a reference video, compare the contact sheet and metrics side-by-side against the reference for:
   - **Motion density (`MAD`)** and **shot cadence** (avg shot length `<= 2.5s` for Reels/teasers; no multi-second frozen slides).
   - **Transition variety** (kinetic cuts/zooms/flashes on musical beats rather than repetitive plain dissolves).
   - **Audio loudness & groove** (`-14.0 ± 2.5 LUFS`, beat peaks aligned to cuts within `<= 0.15s`).

---

## 3. Optional Reference Perceptual Quality (VMAF)

When an uncompressed reference master exists, run:
```bash
ffmpeg -i encoded.mp4 -i reference.mp4 -lavfi "libvmaf=log_fmt=json:log_path=vmaf.json" -f null -
```
Target `VMAF >= 90` for high-quality web/YouTube masters.

## 4. Output Artifact

Always write the structured Markdown report to `reports/video_quality_report.md` (using [quality-report.md](../templates/quality-report.md)) and retain the inspected contact sheet alongside it during verification.
