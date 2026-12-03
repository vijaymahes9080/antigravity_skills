---
name: design-memory
description: Read and persist durable project-specific design decisions into design-system.md. Use at the start of any UI task to retrieve decisions, and at the end of design tasks to record permanent choices.
---

# Master Design Memory & Decision Persistence

## 1. Intended Role & Domain
- **Primary Domain**: Design Systems & Cross-Session Architectural Memory
- **Target Roles**: Design Systems Architect, Principal Frontend Engineer, UI/UX Lead
- **Architectural Layer**: Layer 1 (Foundational Context & Persistence)

Maintain persistent, project-local design intelligence and architectural decisions. Ensure long-term design coherence across agent sessions by treating `design-system.md` (or `.interface-design/system.md`) at the workspace root as the single source of truth.

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "read design memory", "update design-system.md", "record design decision", "check project tokens", "what fonts/colors does this project use".
- **Contextual Inferences**:
  - **At the start of any UI task**: Inspect and retrieve established project design decisions before writing CSS, Tailwind, or component markup.
  - **At the conclusion of design tasks**: Record durable decisions, new semantic tokens, typography choices, and pattern conventions.
- **Explicit Exclusions**:
  - Do NOT use for writing one-off temporary notes, sprint tasks, or debug logs.
  - Do NOT store API keys, credentials, environment secrets, or user PII (strict prohibition).

## 3. Real-Time Execution & Research Workflow

### Phase 1: Live Environment Probe & Memory Retrieval
Before modifying any UI, probe the workspace to locate existing design memory and live token files:
```powershell
# 1. Locate design memory files
Get-ChildItem -Path . -Include "design-system.md","DESIGN.md","system.md" -Recurse -Depth 3 -ErrorAction SilentlyContinue

# 2. Probe live CSS/Tailwind token sources
Get-ChildItem -Path . -Include "tailwind.config.*","tokens.css","globals.css","theme.ts" -Recurse -Depth 4 -ErrorAction SilentlyContinue
```
1. Parse established tokens (colors, typography, spacing, radii, breakpoints) and component conventions from `design-system.md`.
2. If `design-system.md` does not exist, inspect `package.json`, `tailwind.config.*`, or `src/styles/*.css` to infer incumbent tokens, or invoke `design-init` to bootstrap one.
3. If migrating or adopting a new UI library (e.g., Tailwind v4 `@theme`, Radix, shadcn/ui), use `search_web` to verify current token syntax and CSS custom property conventions.

### Phase 2: Authoritative `design-system.md` Schema
```markdown
# Design System - [Project Name]
_Last Updated: [ISO Date] | Architecture Version: 2.x_

## 1. Visual Direction & Archetype
- **Aesthetic Persona**: [e.g., Clean Data-Dense Developer Console with subtle dark elevation]
- **Target Audience**: [e.g., Cloud Infrastructure Engineers]

## 2. Semantic Color Token System
- Canvas Background: `--color-bg-canvas: #090d16`
- Surface Raised: `--color-surface: #111827`
- Primary Brand Accent: `--color-primary: #3b82f6`
- Text Primary: `--color-text-primary: #f9fafb`
- Status Colors: Error `#ef4444`, Warning `#f59e0b`, Success `#10b981`

## 3. Typography System
- Display Font: [Family, e.g., 'Inter', weights 600, 700]
- Body Font: [Family, e.g., 'Inter', weights 400, 500]
- Code / Monospace: [Family, e.g., 'JetBrains Mono']
- Scale Ratio: [e.g., Minor Third 1.200]

## 4. Spacing & Spatial Geometry
- Grid Multiplier: 4px / 8px base
- Border Radii: Sm 4px, Md 8px, Lg 12px, Full 9999px
- Elevation: Layered natural shadows with 1px semi-transparent borders

## 5. Component Patterns & Conventions
- Buttons: Primary, Secondary Ghost, Destructive with active tactile scaling
- Forms: Explicit labels, floating helper text, high-contrast focus rings
- Empty States: Actionable icon + description + primary action

## 6. Responsive Breakpoints
- Mobile: 320px - 480px
- Tablet: 768px - 1024px
- Desktop: 1280px+

## 7. Decision Log
| Date | Decision | Rationale |
|---|---|---|
| YYYY-MM-DD | Adopted semantic `--color-surface` | Decouples dark mode elevation from raw hex |
```

### Phase 3: Post-Task Memory Persistence & Git Sync
1. Append or update `design-system.md` with any newly introduced tokens, breakpoints, or component patterns.
2. Record the ISO date and brief architectural justification in `## 7. Decision Log`.
3. Verify the diff with `git diff design-system.md` and stage it alongside the UI code changes so future sessions inherit the updated state.

## 4. Efficiency, Effectiveness & Creativity
- **Zero-Drift Token Sync**: Cross-reference `design-system.md` against `tailwind.config.*` or `:root` CSS variables in one pass so documentation never lags behind implementation.
- **Decision Log Pattern**: Keeping `## 7. Decision Log` (`Date | Decision | Rationale`) prevents future agents from re-litigating settled aesthetic choices.
- **Diff-Driven Updates**: Use `git diff --name-only HEAD` at the end of a UI session to see which style/component files changed, and only update the corresponding sections of `design-system.md`.

## 5. Verification Gates & Quality Standards
- [ ] `design-system.md` exists at workspace root (or `.interface-design/system.md`) and is valid Markdown.
- [ ] Zero hardcoded secrets, API keys, or PII present in `design-system.md`.
- [ ] Every newly introduced CSS variable or Tailwind theme token is documented in `design-system.md`.
- [ ] Cross-references: `design-init` (bootstrap), `design-review` (pre-merge validation), `design-systems-engineer` (code token implementation).

## 6. Anti-Patterns & Edge Cases
- **Silent Token Invention**: Introducing `#3b82f6` or `14px` in a component without checking or updating `design-system.md` causes visual fragmentation. Always check memory first.
- **Stale Memory**: If `design-system.md` contradicts the live CSS/Tailwind config, flag the drift and reconcile with the user before proceeding.
- **Over-Documentation**: Do not dump entire component source files into `design-system.md`; store tokens, contracts, and architectural decisions only.
