---
name: audio-production
description: >-
  Voiceover generation (Kokoro-TTS, edge-tts, or configured API), audio
  cleanup, sound design, background music ducking, and EBU R128 mastering.
  Lead agent: Audio Agent.
---

# Audio Production & Mastering

## Covered Capabilities
- Voiceover Generation (Kokoro-TTS local, `edge-tts` online, or user API)
- Audio Cleanup (`highpass`, `afftdn`, `acompressor`)
- Sound Design & Background Music Integration
- Audio Mixing and Mastering (`sidechaincompress` ducking + `loudnorm` `-14 LUFS`)

## Workflow
1. **Generate or Ingest Voiceover:** Prefer local `kokoro` if installed, or `edge-tts` if online. For synthetic test beds without TTS, generate clean tone/speech placeholders explicitly labeled as test audio.
2. **Clean Voiceover:** Apply `highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3`.
3. **Mix & Duck Music:** Use `sidechaincompress` keyed by voiceover so music drops automatically during speech.
4. **Normalize:** Enforce EBU R128 (`I=-14:TP=-1.0:LRA=7`) and verify via `render_validator.py`. See `../../references/audio-engineering.md`.
