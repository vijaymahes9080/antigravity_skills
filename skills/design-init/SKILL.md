---
name: design-init
description: Initialize and define an intentional visual direction for the active project - design tokens, typography, color system, spacing grid, and design-system.md foundation. Use when starting a new UI feature, establishing a design language, or onboarding a project to a cohesive design system.
---

# Master Design System Initialization

## 1. Intended Role & Domain
- **Primary Domain**: UI/UX Architecture & Design Systems
- **Target Roles**: Design Systems Engineer, Frontend Architect, Product Designer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: Starting a new frontend project with no design language, introducing a centralized token system, or formalizing `design-system.md`.
- **Explicit Exclusions**:
  - Refining an existing palette → use `design-colorize`
  - Modifying typography hierarchy → use `design-typeset`
  - Persisting incremental daily decisions → use `design-memory`

## 3. Real-Time Execution & Research Workflow
1. **Stack & Environment Discovery**:
   ```powershell
   Get-ChildItem -Path . -Recurse -Depth 2 -Filter "package.json", "pubspec.yaml", "tailwind.config.*", "tokens.css"
   ```
   - If `design-system.md` already exists, extend it rather than overwriting.
2. **Domain-Tailored Style, Palette & Typography Query**:
   ```bash
   python "$HOME/.gemini/config/skills/frontend-ui-ux-intelligence/scripts/search.py" "<product-keywords>" --domain style --stack <stack>
   python "$HOME/.gemini/config/skills/frontend-ui-ux-intelligence/scripts/search.py" "<product-keywords>" --domain color
   python "$HOME/.gemini/config/skills/frontend-ui-ux-intelligence/scripts/search.py" "<product-keywords>" --domain typography
   ```
3. **Establish Core Semantic Design Tokens (`tokens.css`)**:
   - Define surface/canvas (`--color-bg-canvas`, `--color-surface-subtle`, `--color-surface-raised`), text (`--color-text-primary`, `--color-text-secondary`, `--color-text-muted`), brand (`--color-brand-primary`, `--color-brand-hover`), status (`success`, `warning`, `error`, `info`), typography scale (`--font-size-xs` to `--font-size-4xl`), 4px/8px spacing scale (`--space-1` to `--space-12`), and radius/elevation tokens.
4. **Persist `design-system.md`**:
   - Document the chosen aesthetic direction, token table, component rules, and accessibility targets.

## 4. Efficiency, Effectiveness & Creativity
- **Semantic Naming**: Name tokens by role (`--color-surface-raised`), never by raw hue (`--blue-500`), so theme switching and dark/light parity require zero component rewrites.
- **60-30-10 Surface Discipline**: Allocate 60% to neutral canvas, 30% to subtle/raised surfaces, and 10% to brand accent—keeping visual hierarchy effortless.

## 5. Verification Gates & Quality Standards
- **Contrast & Token Gate**: Verify all text/surface token pairs meet WCAG 2.2 AA (`>= 4.5:1` normal text, `>= 3:1` large text) and that `tokens.css` is imported at the app root.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Hardcoding hex values in components instead of referencing CSS custom properties.
- **Edge Case**: Legacy codebase with inline styles—introduce `tokens.css` at root and migrate high-traffic primitives (Button, Card, Input) first.

## Master-Level Verification Gates
- **Token Foundation Gate**: Confirm `design-system.md` or token files define typography scale, spacing rhythm, color semantics, and border radii before component work begins.
- **Aesthetic Differentiation Gate**: Ensure the chosen direction avoids generic default templates and establishes a clear visual hierarchy.

## Anti-Patterns to Avoid
- **Unanchored Styling**: Writing ad-hoc Tailwind/CSS values before establishing shared design tokens.
- **Over-Tokenization**: Creating hundreds of unused tokens instead of a focused, composable scale.
