# WCAG 2.2 Success Criteria, Legal Reality & APCA Contrast

## 1. WCAG 2.2 High-Impact Criteria (Beyond WCAG 2.1)

WCAG 2.2 (W3C Recommendation) is the baseline referenced by ADA Title II/III updates and the European Accessibility Act (EAA). Audits must explicitly check these high-failure criteria:

| Criterion | Level | Requirement | Common Violation & Fix |
|---|---|---|---|
| **2.4.11 Focus Not Obscured (Min)** | AA | Focused element cannot be completely hidden by author-created sticky headers, footers, or floating chat widgets | Set `scroll-padding-top` / `scroll-padding-bottom` on `html` equal to sticky bar height + `16px` |
| **2.4.13 Focus Appearance** | AAA | Focus indicator area >= `2px` perimeter of unfocused component with `>= 3:1` contrast change | Use `outline: 2px solid var(--focus-ring); outline-offset: 2px;` with verified contrast against both light/dark surfaces |
| **2.5.7 Dragging Movements** | AA | Any drag-and-drop, slider, or Kanban reorder must have a single-pointer click/tap alternative | Add move-up/move-down menu buttons or explicit numeric steppers alongside drag handles |
| **2.5.8 Target Size (Minimum)** | AA | Interactive targets >= `24 × 24 CSS px` (or >= 24px diameter clearance from adjacent targets) | Pad icon buttons (`min-w-11 min-h-11` for `44px` touch comfort; never < `24px`) |
| **3.2.6 Consistent Help** | A | Support/help links appear in the same relative order across pages | Keep help/support link pinned in the same header/footer landmark slot |
| **3.3.7 Redundant Entry** | A | Information previously entered in the same session is auto-populated or selectable | Carry shipping/contact fields across multi-step checkout without re-typing |
| **3.3.8 Accessible Authentication (Min)** | AA | No cognitive function test (memorizing passwords, transcribing codes, puzzle CAPTCHAs) unless copy/paste, password managers, WebAuthn/passkeys, or email magic links work | Never add `onPaste={e => e.preventDefault()}` on password/OTP fields; set `autocomplete="current-password"` / `"one-time-code"` and offer Passkeys |

## 2. APCA vs. WCAG 2.x Contrast: The Legal & Design Reality

- **What APCA Solves**: The Accessible Perceptual Contrast Algorithm (Lc values) accounts for font weight, font size, and light-on-dark vs dark-on-light polarity—catching thin `12px` light-gray text that accidentally passes WCAG 2.x math or dark-mode orange buttons where WCAG 2.1 math disagrees with human vision.
- **Compliance Boundary (2026+)**: APCA remains exploratory for WCAG 3.0 drafts and is **not** accepted as a legal replacement for WCAG 2.2 SC 1.4.3 (`4.5:1` body, `3.0:1` large text) or SC 1.4.11 (`3.0:1` UI components/icons).
- **Recommended Dual-Check**: Meet WCAG 2.2 `4.5:1` / `3.0:1` strictly for compliance, then use APCA (`Lc >= 60` body, `Lc >= 45` large/UI) as an additional perceptual sanity check for thin weights and dark surfaces.
