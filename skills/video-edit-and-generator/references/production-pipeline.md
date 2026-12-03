# End-to-End Video Production Pipeline & Style Presets

## 1. The 17-Stage Production Pipeline

| Stage | Name | Responsible Agent | Artifact / Output |
|---|---|---|---|
| 1 | **User Idea** | Orchestrator | Raw prompt & constraints |
| 2 | **Intent Analysis** | Creative Director | Task classification & capability check (`env_check.py`) |
| 3 | **Creative Direction** | Creative Director | Style preset, aspect ratio, palette, typography |
| 4 | **Script Generation** | Script & Storyboard | Time-coded narration & on-screen copy |
| 5 | **Storyboard** | Script & Storyboard | `storyboard.md` with shot types & transitions |
| 6 | **Scene Breakdown** | Script & Storyboard | `scenes[]` populated in `project-manifest.json` |
| 7 | **Asset Collection / AI Gen** | AI Generation / Editing | Verified local footage + AI-generated B-roll/frames |
| 8 | **Voiceover & Audio** | Audio Agent | Synthesized/recorded VO + `.srt`/`.ass` timestamps |
| 9 | **Timeline Construction** | Video Editing | `editing-plan.md` (EDL) / optional `.otio` |
| 10 | **Video Editing** | Video Editing | Trimmed, concatenated, speed-ramped, beat-synced base |
| 11 | **Motion Graphics & VFX** | Motion Graphics / VFX | Remotion/GSAP overlays, kinetic text, Blender 3D |
| 12 | **Color Grading** | Cinematography & VFX | Color correction, LUTs, skin-tone & shot matching |
| 13 | **Audio Mixing** | Audio Agent | Voiceover EQ, sidechain music ducking, `-14 LUFS` norm |
| 14 | **Rendering** | Editing / Motion / FFmpeg | Master deliverable (`H.264` / `ProRes` / `VP9`) |
| 15 | **Quality Assurance** | Quality Assurance | `render_validator.py` + `reports/video_quality_report.md` |
| 16 | **Final Video Export** | Platform Export | Approved master file |
| 17 | **Platform-Specific Versions** | Platform Export | 16:9 YouTube, 9:16 Reels/TikTok, 1:1 LinkedIn, thumbnails |

---

## 2. The 18 Production Style Presets

Do **not** apply a single generic template to every project. Select the matching preset and adapt `fps`, `aspect_ratio`, pacing, typography, and audio targets:

| # | Style | Typical Aspect | Pacing (Avg Shot) | Typography & Motion | Audio Profile |
|---|---|---|---|---|---|
| 1 | **Cinematic Storytelling** | 16:9 / 2.39:1 | 3.0–6.0s | Minimal serif/sans lower-thirds, slow ease-in-out | Dramatic score, subtle SFX, `-14 LUFS` |
| 2 | **Documentary** | 16:9 | 2.5–5.0s | Clean sans-serif name/location plates, archival Ken Burns | Clear VO + ambient bed (`-22 dB` under VO) |
| 3 | **Educational Explainer** | 16:9 | 2.0–4.0s | High-contrast diagrams, callouts, Remotion/GSAP | Crisp VO, light marimba/synth bed |
| 4 | **Tech Product Ad** | 16:9 / 9:16 | 0.8–2.0s | Bold geometric sans, snappy spring physics | Percussive beat-synced track, whoosh SFX |
| 5 | **SaaS Product Demo** | 16:9 | 2.0–4.0s | Cursor zoom, UI highlight boxes, clean badges | Friendly narration, subtle UI clicks |
| 6 | **YouTube Long-Form** | 16:9 | 2.5–5.0s | Chapter cards, B-roll J-cuts, dynamic subtitles | Broadcast VO (`-14 LUFS`), low-fatigue bed |
| 7 | **Instagram Reels** | 9:16 | 0.8–1.8s | Hook in first 1.5s, centered bold captions (safe zone) | Trending/energetic beat, punchy VO |
| 8 | **TikTok Short** | 9:16 | 0.6–1.5s | Word-by-word highlighted captions, fast jump cuts | High-energy hook, tight compression |
| 9 | **Motion Graphics** | 16:9 / 1:1 | 1.5–3.0s | Pure Remotion/GSAP vector & kinetic type | Rhythmic electronic bed + sync SFX |
| 10 | **3D Animation** | 16:9 | 2.5–5.0s | Blender Cycles/EEVEE camera moves, minimal HUD | Spatial/cinematic sound design |
| 11 | **Corporate Presentation** | 16:9 | 4.0–7.0s | Brand-locked palette, clean lower thirds, charts | Warm VO, understated corporate pad |
| 12 | **Promotional Video** | 16:9 / 9:16 | 1.2–2.5s | CTA end-card, high-contrast benefit bullets | Upbeat driving track |
| 13 | **Science & Tech** | 16:9 | 2.5–4.5s | Data viz, schematics, monospace labels | Authoritative VO, ambient synth |
| 14 | **AI-Generated Film** | 16:9 / 21:9 | 2.0–4.0s | Consistent seed/character prompts, film grain | Atmospheric score + foley |
| 15 | **Software Tutorial** | 16:9 | 3.0–6.0s | Screen capture + zoom-to-cursor + keystroke badges | Dry, ultra-clear VO, minimal/no music |
| 16 | **Podcast Video Edit** | 16:9 / 9:16 | 3.0–8.0s | Multi-cam speaker cut, waveform/caption overlay | Dialogue-focused (`-16 LUFS` / `-14 LUFS`), noise gate |
| 17 | **News-Style Explainer** | 16:9 / 9:16 | 1.5–3.0s | Lower-third ticker, source citations, split-screen | Urgent percussive bed, crisp anchor VO |
| 18 | **Faceless Educational** | 16:9 / 9:16 | 1.5–3.0s | Stock/AI B-roll + animated captions + icon callouts | Engaging AI/human VO, lo-fi/ambient bed |
