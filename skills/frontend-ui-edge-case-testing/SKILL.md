---
name: frontend-ui-edge-case-testing
description: Try to break a piece of UI by feeding it worst-case data — long names, unbreakable emails, one-letter names, missing fields, huge counts, zero items, long labels, non-Latin text, emoji, extreme numbers — then render it behind a "Demo data / Worst case" toggle and report everything that broke, with the fix for each. Use when the user asks to stress-test, break, or find edge cases in a component or screen, or to "try the worst case". For visual design critique use emil-design-eng; for motion use review-animations.
---

# Master Frontend UI Edge-Case & Worst-Case Testing

## 1. Intended Role & Domain
- **Primary Domain**: Adversarial Frontend QA & Data-Boundary Resilience
- **Target Roles**: Design Engineer, Frontend QA Specialist
- **Architectural Layer**: Layer 2 (Specialized UI Testing Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"stress-test UI"`, `"break this component"`, `"try the worst case"`, `"edge case testing"`, `"Demo data / Worst case"`.
- **Initial Response Rule**: When invoked *without* a specific question, respond **only** with:
  > I'm ready to throw the worst realistic data at your UI and show you what breaks, my standards come from Emil Kowalski's design engineering philosophy.
- **Explicit Exclusions**:
  - Visual taste critique -> use `frontend-interaction-design-polish` (`emil-design-eng`).
  - Motion/animation critique -> use `frontend-ui-animation-design`.

## 3. Real-Time Execution & Research Workflow
1. **Phase 1 — Map the Surface**: List every rendered value, its source (`member.name`, `workspace.memberCount`), type, schema/DB limit (Zod/Prisma/HTML `maxLength`), or `"unbounded"`.
2. **Phase 2 — Build the Worst Case**: Load [CATALOG.md](CATALOG.md). Assemble a realistic, schema-backed worst-case fixture (e.g., `Aleksandra Wiśniewska-Kowalczyk`, `bartholomew.fitzgerald@northwind-industries-holdings.example.com`, `Jo`, `1,284`, plus Empty `0`, One `1`, and Huge `1,000+` states). Never use nonsense `"aaaa..."` strings.
3. **Phase 3 — Wire Dev-Only Toggle**: Add a plain, fixed bottom-center segmented control (`Demo / Worst case / Empty / One / 1,000 rows`) persisted via `?data=worst` URL param, swapping data at the fixture/API boundary (never edit component CSS to fake a break).
4. **Phase 4 — Break It**: Check at real container width, `320px`, widest layout, `200%` browser zoom, dark mode, and `dir="rtl"`.
5. **Phase 5 — Report & Stop**: Output `Part 1 — What broke` (Broken / Ugly / Fragile with `file:line`), `Part 2 — Decisions for you` (truncate vs wrap vs middle-truncate), and `Part 3 — What held up`. Stop and wait for `fix all` / `fix 1, 3`.
6. **Phase 6 — Fix on Request**: Apply requested fixes, then re-verify all toggle states including Demo.

## 4. Efficiency, Effectiveness & Creativity
- **Failure Signature Shortcuts**: Squished avatar -> `flex-shrink: 0`; flex text overflow -> `min-width: 0`; unbreakable email -> `overflow-wrap: anywhere`; `"1 members"` -> `Intl.PluralRules`; jittering numbers -> `font-variant-numeric: tabular-nums`.
- **Live Dev-Server Probe**: When a dev server is running, verify `?data=worst` and `dir="rtl"` across viewports (`320px`, `1440px`) in a headless browser or Playwright script so breaks are observed, not guessed.

## 5. Verification Gates & Quality Standards
- Every rendered field in the component is mapped with a source and limit.
- Toggle is strictly dev-only and never ships to production.

## 6. Anti-Patterns & Edge Cases
- **Nonsense Data**: `"aaaa..."` gets dismissed by designers; always use plausible real-world data.
- **Fixing Before Reporting**: Truncate vs. wrap is a design decision—report all breaks first unless `+ fix` was requested.

## Master-Level Verification Gates
- **Worst-Case Data Gate**: Test with 1-character names, 80-character unbreakable strings/emails, zero-item empty states, 99,999+ counts, RTL/non-Latin text, and missing optional fields.
- **Overflow & Truncation Gate**: Confirm `min-w-0`, `truncate` / `line-clamp`, and `break-words` prevent horizontal scrollbars or overlapping elements.

## Anti-Patterns to Avoid
- **Happy-Path-Only Testing**: Designing cards and tables solely around 2-word English names and 3-item lists.
