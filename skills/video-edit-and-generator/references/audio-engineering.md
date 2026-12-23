# Audio Engineering, Voiceover, Mixing & Loudness

## 1. Loudness & Headroom Targets (EBU R128 / ITU-R BS.1770)

| Target | Integrated Loudness (I) | True Peak (TP) | Loudness Range (LRA) |
|---|---|---|---|
| **YouTube / TikTok / Reels / Web** | `-14.0 LUFS` (±1.0) | `<= -1.0 dBTP` | `4–10 LU` |
| **Podcasts / Spoken Word** | `-16.0 LUFS` (±1.0) | `<= -1.0 dBTP` | `3–8 LU` |
| **Broadcast / Cinema** | `-24.0 LUFS` (±1.0) | `<= -2.0 dBTP` | `6–15 LU` |

## 2. Voiceover Cleanup & Two-Pass Mastering Chain (FFmpeg)

```bash
ffmpeg -i raw_vo.wav -af "highpass=f=80,afftdn=nf=-25,acompressor=threshold=-18dB:ratio=3:attack=5:release=50,loudnorm=I=-14:TP=-1.0:LRA=7" -ar 48000 -ac 2 clean_vo.wav
```
- Always resample mixed outputs to `48000 Hz` (`-ar 48000`)—mixing `44.1 kHz` music beds with `48 kHz` camera audio without explicit `aresample=async=1:first_pts=0` causes subtle cumulative pitch/sync drift on long timelines.

## 3. Beat-Synced Multi-Track Sidechain Ducking

Duck background music `-10 dB` to `-15 dB` automatically whenever voiceover is active, while keeping transients snappy (`attack=20ms`, `release=250ms`):

```bash
ffmpeg -i clean_vo.wav -i bg_music.mp3 -filter_complex \
  "[1:a]aresample=48000,volume=0.22[music]; \
   [0:a]aresample=48000,asplit=2[vo_sc][vo_mix]; \
   [music][vo_sc]sidechaincompress=threshold=0.02:ratio=6:attack=20:release=250[ducked]; \
   [vo_mix][ducked]amix=inputs=2:duration=first:dropout_transition=2,loudnorm=I=-14:TP=-1.0:LRA=7[aout]" \
  -map "[aout]" -c:a aac -b:a 192k -ar 48000 mixed_audio.m4a
```
- **Windows PowerShell Quoting Trap**: PowerShell 5.1 splits unquoted `;` inside filtergraphs and misparses nested double quotes or `[0:a]` labels unless the entire `-filter_complex` string is single-quoted, or better yet, written to `filtergraph.txt` and passed via `-filter_complex_script filtergraph.txt`.

## 4. TTS, Transcription & Voice Consent Ethics

- **Explicit Voice Consent Gate**: Never clone a real speaker's voice without verified written consent and licensed/authorized source stems; default to synthetic preset voices (`Kokoro-TTS`, `edge-tts`) or royalty-free music stems.
- **Local Offline TTS**: `Kokoro-TTS` (`hexgrad/kokoro`, Apache 2.0) when Python ML stack is installed.
- **Zero-Key Online TTS**: `edge-tts` (`rany2/edge-tts`) when internet is available and no API key is configured.
- **Commercial API TTS**: ElevenLabs / OpenAI TTS only when explicit user API keys are present in environment.
- **Transcription (STT)**: `faster-whisper` (MIT) or `whisper.cpp` (MIT) with `word_timestamps=True` for `.srt` / `.ass` subtitle generation (target `<= 22` chars/sec reading speed).
