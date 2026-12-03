---
name: frontend-web-interface-guidelines
description: Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices". [Consolidated Master Skill: design-audit]
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---

# Master Web Interface Guidelines & Craft Compliance

> [!NOTE]
> **Consolidated Master Workflow**: This skill is the Vercel Web Interface Guidelines alias for [design-audit](../design-audit/SKILL.md). All automated guideline fetching, WCAG 2.2 AA/AAA accessibility checks, Core Web Vitals audits, and component consistency verifications are executed through the master `design-audit` engine.

## 1. Intended Role & Domain
- **Primary Domain**: Frontend Craft Compliance, Accessibility & UX Auditing
- **Target Roles**: Staff Frontend Engineer, Design Engineer, Accessibility Specialist
- **Architectural Layer**: Presentation & Interaction Layer
- **Supported Invocations**: `/frontend-web-interface-guidelines`, `/design-audit`, `/wcag`, `/accessibility`

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "review my UI", "check accessibility", "audit design", "check my site against best practices", "Vercel web interface guidelines".
- **Contextual Inferences**: Pre-release UI code reviews, accessibility compliance checks, or auditing generated frontend components.
- **Explicit Exclusions**:
  - Do **NOT** use for live browser DOM debugging on a running dev server -> use `/design-live`.
  - Do **NOT** use for aesthetic direction exploration -> use `/design-prototype` or `/design-critique`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Dynamic Guidelines Retrieval
Fetch the latest Vercel Web Interface Guidelines before auditing (fall back to `search_web` if offline or rate-limited):
```bash
curl -sS https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md | head -n 60
# Scope audit to recently changed UI files when reviewing a PR
git diff --name-only HEAD~1 2>$null | rg "\.(tsx|jsx|vue|svelte|css|html)$"
```

### Step 2 - Static Code & Accessibility Inspection
Scan target files for common craft and WCAG 2.2 violations:
```bash
# Check for missing alt text, clickable divs, or missing focus-visible styles
rg -n "<img(?![^>]*alt=)|<div[^>]*onClick|outline-none(?![^>]*focus-visible)" src/
```
- **Interactive Semantics**: Ensure buttons are `<button>` and navigation is `<a href>`, never clickable `<div>`s.
- **Focus & Touch Targets**: Verify `:focus-visible` rings and minimum `44x44px` touch targets on mobile.
- **Layout Stability**: Check that images/embeds define explicit `width`/`height` or `aspect-ratio` to prevent CLS.

### Step 3 - Structured `file:line` Diagnostic Report
Output findings grouped by severity (**Critical -> Warning -> Polish**) with exact `file:line` citations and concrete fixes.

## 4. Efficiency, Effectiveness & Creativity
- **Severity-First Triage**: Fix keyboard traps, missing labels, and contrast failures (Critical) before debating spacing polish.
- **Automated Gate**: Pair static `rg` checks with `axe-core` or ESLint `jsx-a11y` when available in `package.json`.

## 5. Verification Gates & Quality Standards
- **Zero Critical Accessibility Violations**: All interactive controls keyboard-reachable and screen-reader labeled.
- **Lint & Typecheck Clean**: `npm run lint` / `npx tsc --noEmit` passes after remediation.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — `outline: none` Without Replacement**: Removing browser focus outlines without a custom `:focus-visible` ring breaks keyboard navigation.
- **Edge Case — Custom Modals/Dropdowns**: Must trap focus while open, close on `Escape`, and restore focus to the trigger element on close.
