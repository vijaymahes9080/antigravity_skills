# Editing Plan (EDL) — {{PROJECT_NAME}}

- **Timebase:** `{{FPS}} fps`
- **Target Output:** `{{OUTPUT_PATH}}`

## Video Track (`V1` Base + `V2` Overlays)

| Clip ID | Scene ID | Track | Source File | Source In | Source Out | Timeline In | Timeline Out | Speed | Filters / Notes |
|---|---|---|---|---|---|---|---|---|---|
| `CLIP-001` | `SCN-001` | `V1` | `assets/intro.mp4` | `00:00.0` | `00:05.0` | `00:00.0` | `00:05.0` | `1.0x` | Scale/pad to `1920x1080`, `yuv420p` |
| `CLIP-002` | `SCN-002` | `V1` | `assets/main.mp4` | `00:02.0` | `00:12.0` | `00:04.5` | `00:14.5` | `1.0x` | `xfade=transition=fade:duration=0.5` |

## Audio Tracks (`A1` Voiceover, `A2` Music, `A3` SFX)

| Track ID | Role | Source File | Timeline In | Timeline Out | Gain / Processing |
|---|---|---|---|---|---|
| `AUD-VO-001` | Voiceover | `assets/vo.wav` | `00:00.5` | `00:14.0` | `highpass=80`, `acompressor`, `-14 LUFS` |
| `AUD-BGM-001` | Music | `assets/bgm.mp3` | `00:00.0` | `00:14.5` | `sidechaincompress` ducked under `A1` |
