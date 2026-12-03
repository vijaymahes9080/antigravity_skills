---
name: design-review
description: Holistic pre-merge UI review covering design-system token compliance, cross-viewport consistency, edge-case stress testing, and sign-off gate. Use before merging UI changes or preparing for production deployment.
---

# Master Design Review & Pre-Merge Gate

## 1. Intended Role & Domain
- **Primary Domain**: Frontend Quality Assurance & Release Governance
- **Target Roles**: Design Systems Reviewer, Staff Frontend Engineer, Release Gatekeeper
- **Architectural Layer**: Layer 3 (Verification & Pre-Merge Gate)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "design review", "pre-merge UI check", "review UI PR", "check design system compliance", "UI sign-off".
- **Contextual Inferences**: A UI feature or redesign is complete and pending PR approval or production merge.
- **Explicit Exclusions**:
  - Initial aesthetic critique -> use `design-critique`.
  - Deep WCAG 2.2 / Core Web Vitals code audit -> use `design-audit`.
  - Initial project setup -> use `design-init`.

## 3. Real-Time Execution & Research Workflow

### Stage 1: Git Diff Scoping & Design Token Compliance
Scope the review to files changed in the current branch/PR, then scan for hardcoded values that bypass `design-system.md` / `tokens.css`:
```powershell
# 1. List modified UI files
$uiFiles = git diff --name-only HEAD | Where-Object { $_ -match '\.(tsx|jsx|css|scss|vue|svelte)$' }
$uiFiles

# 2. Scan for raw hex colors in modified UI files
$uiFiles | ForEach-Object {
  Select-String -Path $_ -Pattern '#[0-9a-fA-F]{3,8}\b'
}
```
- **Color Tokens**: All colors must reference semantic tokens (`var(--color-primary)`, `var(--color-surface)`).
- **Spacing Scale**: Paddings/margins must use 4px/8px multiples.
- **Typography & Elevation**: Map directly to scale tokens (`--font-size-lg`) and elevation hierarchy.

### Stage 2: Cross-Viewport Matrix
| Viewport Profile | Resolution | Verification Gate |
|---|---|---|
| **Mobile Narrow** | 320px - 375px | Zero horizontal scroll; touch targets >= 44px; collapsed nav |
| **Mobile Standard** | 390px - 430px | Comfortable line length; thumb-zone reachability |
| **Tablet Portrait** | 768px - 834px | Multi-column layouts collapse or reflow gracefully |
| **Desktop Standard** | 1280px - 1440px | Balanced container width (`max-w-7xl`); readable line lengths |
| **Ultra-Wide** | 1920px+ | Proper container centering; no unbounded stretching |

### Stage 3: Edge-Case & Stress Testing
- **String Extremes**: Extra-long names (`Alexandrina Montgomery-Westerfield`), empty fields, unbreakable strings/URLs.
- **Data Densities**: Empty state (0 records), single item, 10,000+ items pagination.
- **Localization & Async**: Non-Latin/RTL scripts, skeleton loading states, error banners, idempotent retry actions.

### Stage 4: Structured Review Report & Sign-Off
```markdown
# UI Pre-Merge Review - [Feature Name]
## 1. Token Compliance: PASS / CONDITIONAL / FAIL
## 2. Cross-Viewport Matrix: PASS / FAIL
## 3. Edge-Case Findings: [Summary]
## 4. Final Sign-Off: [APPROVED FOR MERGE] / [CHANGES REQUESTED]
```

## 4. Efficiency, Effectiveness & Creativity
- **Automated Diff Scoping**: Only audit files touched in `git diff` plus their shared layout parents, rather than re-auditing the entire repository.
- **PR Comment Integration**: If reviewing a GitHub PR, post the structured review directly with `gh pr comment <number> --body-file review.md`.
- **Cross-References**: Pair with `design-audit` (WCAG/CWV), `design-memory` (update `design-system.md` post-merge), and `frontend-ui-edge-case-testing`.

## 5. Verification Gates & Quality Standards
- [ ] Zero undeclared raw hex/rgb values in modified UI files.
- [ ] Zero horizontal overflow at 320px and 1920px+.
- [ ] All interactive elements keyboard-accessible with visible focus rings.
- [ ] Empty, loading, and error states implemented and verified.

## 6. Anti-Patterns & Edge Cases
- **Happy-Path-Only Review**: Approving a PR based solely on a 1440px screenshot with ideal 2-word mock data.
- **Silent Token Bypass**: Allowing "just one" hardcoded `#3b82f6` in a hotfix PR without tracking it.
