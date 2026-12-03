# Automated Quality Assurance (15-Point Gate)

Every rendered deliverable **must** pass `scripts/render_validator.py` before being marked complete. Never rely on exit codes alone or assume a render is valid without inspecting the actual output file.

## 1. The 15-Point Validation Checklist

| # | Check | Method / Tool | Pass Criteria |
|---|---|---|---|
| 1 | **File Existence & Non-Zero Size** | `os.path.isfile` & `stat.st_size` | Exists and `size > 0` |
| 2 | **Video Codec** | `ffprobe` (`codec_name`) | Matches manifest (`h264`, `hevc`, `vp9`, `prores`) |
| 3 | **Audio Codec** | `ffprobe` (`codec_name`) | Matches manifest (`aac`, `opus`, `pcm_s16le`) when audio expected |
| 4 | **Resolution** | `ffprobe` (`width` x `height`) | Exact match to manifest `resolution` |
| 5 | **Frame Rate** | `ffprobe` (`r_frame_rate` / `avg_frame_rate`) | Within ±0.05 fps of manifest `fps` |
| 6 | **Duration** | `ffprobe` (`format.duration`) | Within ±0.5s (or ±2 frames) of manifest `duration_sec` |
| 7 | **Audio Presence** | `ffprobe` audio stream count | At least 1 audio stream (unless silent export specified) |
| 8 | **A/V Synchronization** | `ffprobe` `start_time` & stream duration delta | `|video_duration - audio_duration| <= 0.25s` and `|start_delta| <= 0.1s` |
| 9 | **Black Frames** | FFmpeg `blackdetect=d=0.5:pix_th=0.10` | Zero unintended black segments `>= 0.5s` |
| 10 | **Frozen Frames** | FFmpeg `freezedetect=n=-60dB:d=2.0` | Zero unintended freeze segments `>= 2.0s` |
| 11 | **Audio Clipping & Loudness** | FFmpeg `ebur128=peak=true` | True peak `<= -0.5 dBTP`; Integrated LUFS within target range |
| 12 | **Subtitle Timing** | `.srt`/`.ass` parser + duration check | Monotonic timestamps, no overlaps, `end <= video_duration`, CPS `<= 22` |
| 13 | **Missing Assets** | `project_validator.py` | Zero missing or zero-byte referenced assets |
| 14 | **Corrupted Frames** | `ffmpeg -v error -i <file> -f null -` | Exit code `0` and empty `stderr` error log |
| 15 | **Full-File Decoding** | Same full decode pass (`-f null -`) | Decodes 100% of frames without premature EOF or packet errors |

## 2. Optional Reference Perceptual Quality (VMAF)

When an uncompressed reference master exists, run:
```bash
ffmpeg -i encoded.mp4 -i reference.mp4 -lavfi "libvmaf=log_fmt=json:log_path=vmaf.json" -f null -
```
Target `VMAF >= 90` for high-quality web/YouTube masters.

## 3. Output Artifact

Always write the structured Markdown report to `reports/video_quality_report.md` using [quality-report.md](../templates/quality-report.md).
