# Multi-Agent Architecture (`video-edit-and-generator`)

## 1. System Topology

`video-edit-and-generator` uses a **hub-and-spoke orchestrator pattern** backed by a single versioned `project-manifest.json` state file. The Master Orchestrator (`SKILL.md`) routes tasks to 8 logical specialist agents and 11 modular subskills.

```text
                        ┌────────────────────────────┐
                        │   Master Skill Orchestrator│
                        │   (Intent & Task Router)   │
                        └─────────────┬──────────────┘
                                      │
          ┌───────────────────────────┼───────────────────────────┐
          ▼                           ▼                           ▼
┌───────────────────┐       ┌───────────────────┐       ┌───────────────────┐
│ Creative Director │       │ Script & Storybrd │       │ AI Generation Agt │
└─────────┬─────────┘       └─────────┬─────────┘       └─────────┬─────────┘
          └───────────────────────────┼───────────────────────────┘
                                      ▼
                        ┌───────────────────────────┐
                        │  project-manifest.json    │
                        │  (Shared Scene & Asset SSOT)
                        └─────────────┬─────────────┘
          ┌───────────────────────────┼───────────────────────────┐
          ▼                           ▼                           ▼
┌───────────────────┐       ┌───────────────────┐       ┌───────────────────┐
│ Video Editing Agt │       │ Motion Graphics   │       │ Audio Agent       │
└─────────┬─────────┘       └─────────┬─────────┘       └─────────┬─────────┘
          └───────────────────────────┼───────────────────────────┘
                                      ▼
                        ┌───────────────────────────┐
                        │ Cinematography & VFX Agt  │
                        └─────────────┬─────────────┘
                                      ▼
                        ┌───────────────────────────┐
                        │ Quality Assurance Agent   │
                        │ (16-Point Gate + Visual) │
                        └───────────────────────────┘
```

---

## 2. Agent Responsibilities & Contracts

| # | Agent | Inputs | Outputs | Hand-off Criteria |
|---|---|---|---|---|
| 1 | **Creative Director** | User prompt, brand/style constraints | `style_preset`, `aspect_ratio`, `resolution`, `fps`, color/type tokens in manifest | Style and technical spec locked |
| 2 | **Script & Storyboard** | `objective`, `style_preset`, target duration | Narration script, `scenes[]` with `scene_id`, `start_sec`, `end_sec`, `storyboard.md` | Every scene has duration, visual prompt/source, and narration |
| 3 | **AI Generation** | `scenes[]` needing synthetic media | Generated clips/images in `assets/generated/`, updated `asset_path` & seed/model metadata | Assets exist on disk or fallback flagged |
| 4 | **Video Editing** | Raw footage + generated assets + `media_inspector.py` JSON | `editing-plan.md`, cut/trimmed intermediate clips, `.otio` timeline (optional) | Frame-accurate timeline with zero missing assets |
| 5 | **Motion Graphics** | Script, `scenes[]`, design tokens | Remotion `.tsx` compositions or HyperFrames HTML/GSAP scenes, rendered overlays | Deterministic frame-count matches manifest `fps * duration` |
| 6 | **Audio** | Script, raw audio, music/SFX | Voiceover WAV, `.srt`/`.ass` subtitles, mixed/ducked master audio (`-14 LUFS`) | No clipping (`< -1.0 dBTP`), synced to `scenes[]` |
| 7 | **Cinematography & VFX** | Timeline clips, Blender scripts, LUTs | Color-graded, keyed, composited, and reframed master render | Consistent color space (`yuv420p` / Rec.709) and safe margins |
| 8 | **Quality Assurance** | Rendered video file + `project-manifest.json` | `reports/video_quality_report.md`, contact sheet, `qa_results` (`PASS` / `REJECT`) | All 16 technical checks & visual inspection pass |

---

## 3. Shared Data Contract

Every agent reads and updates `project-manifest.json` using deterministic identifiers:
- **Scene IDs:** `SCN-001`, `SCN-002`, ... (monotonic, zero-padded).
- **Timestamps:** Exact seconds (`float`) and frame indices (`int(round(sec * fps))`).
- **Asset References:** Relative or absolute paths verified on disk before rendering.
- **Versioning:** `manifest_version` and `revision` incremented on each stage transition.
