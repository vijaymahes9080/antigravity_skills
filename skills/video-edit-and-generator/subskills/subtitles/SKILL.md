---
name: subtitles
description: >-
  Speech-to-text transcription (faster-whisper / whisper.cpp), subtitle
  synchronization, SRT/ASS styling, burn-in, and accessibility validation.
  Lead agents: Audio Agent + Quality Assurance Agent.
---

# Subtitles, Transcription & Accessibility

## Covered Capabilities
- Speech-to-Text (`faster-whisper` or `whisper.cpp` with word-level timestamps)
- Subtitle Synchronization (`.srt` / `.ass` alignment)
- Accessibility and Subtitle Validation (CPS ≤ 20, max 2 lines, safe margins)

## Workflow
1. **Transcribe:** Run `faster-whisper` (MIT) or `whisper.cpp` (MIT) on clean voiceover audio (`word_timestamps=True`).
2. **Format & Validate Timing:**
   - Ensure monotonic, non-overlapping cues (`start < end <= video_duration`).
   - Keep `<= 42` chars/line, max 2 lines, and reading speed `<= 20` chars/sec.
3. **Render / Burn-in:**
   - Sidecar `.srt` for YouTube/LinkedIn accessibility.
   - Styled `.ass` or Remotion `<Captions>` inside safe zones (for 9:16 Reels/TikTok, keep above bottom 22% UI overlay).
   - FFmpeg burn-in: `ffmpeg -i in.mp4 -vf "subtitles=captions.srt:force_style='FontSize=22,OutlineColour=&H80000000,BorderStyle=3'" out.mp4`.
