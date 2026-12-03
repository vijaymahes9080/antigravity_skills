# Video Quality Assurance Report

- **File:** `{{FILE_PATH}}`
- **Manifest:** `{{MANIFEST_PATH}}`
- **Checked At:** `{{TIMESTAMP}}`
- **Overall Verdict:** `{{VERDICT}}`

---

## Technical Summary

| Metric | Observed | Expected | Status |
|---|---|---|---|
| File Size | `{{SIZE_BYTES}}` bytes | `> 0` | `{{STATUS_EXISTS}}` |
| Video Codec | `{{VIDEO_CODEC}}` | `{{EXP_VIDEO_CODEC}}` | `{{STATUS_VCODEC}}` |
| Audio Codec | `{{AUDIO_CODEC}}` | `{{EXP_AUDIO_CODEC}}` | `{{STATUS_ACODEC}}` |
| Resolution | `{{WIDTH}}x{{HEIGHT}}` | `{{EXP_WIDTH}}x{{EXP_HEIGHT}}` | `{{STATUS_RES}}` |
| Frame Rate | `{{FPS}}` fps | `{{EXP_FPS}}` fps | `{{STATUS_FPS}}` |
| Duration | `{{DURATION}}` s | `{{EXP_DURATION}}` s | `{{STATUS_DUR}}` |
| A/V Sync Delta | `{{AV_DELTA}}` s | `<= 0.25` s | `{{STATUS_SYNC}}` |
| Integrated Loudness | `{{LUFS}}` LUFS | `-14.0 ± 2.0` LUFS | `{{STATUS_LUFS}}` |
| True Peak | `{{TRUE_PEAK}}` dBTP | `<= -0.5` dBTP | `{{STATUS_PEAK}}` |

---

## 15-Point Defect & Integrity Checks

1. File Existence & Non-Zero Size: `{{CHK_1}}`
2. Video Codec Match: `{{CHK_2}}`
3. Audio Codec Match: `{{CHK_3}}`
4. Resolution Match: `{{CHK_4}}`
5. Frame Rate Match: `{{CHK_5}}`
6. Duration Match: `{{CHK_6}}`
7. Audio Presence: `{{CHK_7}}`
8. A/V Synchronization: `{{CHK_8}}`
9. Black Frames (`blackdetect`): `{{CHK_9}}`
10. Frozen Frames (`freezedetect`): `{{CHK_10}}`
11. Audio Clipping & Loudness (`ebur128`): `{{CHK_11}}`
12. Subtitle Timing & Readability: `{{CHK_12}}`
13. Missing Assets (`project_validator.py`): `{{CHK_13}}`
14. Corrupted Frames (`ffmpeg -v error`): `{{CHK_14}}`
15. Full-File Decoding: `{{CHK_15}}`

## Notes & Remediation

{{NOTES}}
