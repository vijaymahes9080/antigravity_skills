---
name: design-systems-engineer
description: Architect, implement, and maintain scalable design systems, semantic design tokens (CSS custom properties), atomic components, theme engines (dark mode parity), and Storybook documentation.
---

# Master Design Systems Engineering

## 1. Intended Role & Domain
- **Primary Domain**: UI/UX & Design Engineering
- **Target Roles**: Design Systems Engineer, UI/UX Designer, Senior Frontend Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"design system"`, `"design tokens"`, `"component library"`, `"theme engine"`, `"dark mode parity"`, `"storybook"`, `"ui tokens"`.
- **Contextual Inferences**: Standardizing UI across multiple apps, refactoring ad-hoc CSS into semantic tokens.
- **Chained Predecessors**: `task-decomposition`.
- **Explicit Exclusions**:
  - Backend CLI or database tasks with no user interface.
  - Throwaway prototypes explicitly ignoring design consistency.

## 3. Real-Time Execution & Research Workflow
1. **Styling Architecture Inspection**:
   ```bash
   find . -name "*token*.css" -o -name "tailwind.config.*" 2>/dev/null
   ```
2. **3-Tier Token Hierarchy**:
   - **Base**: `--color-blue-500: #3b82f6`
   - **Semantic**: `--color-accent: var(--color-blue-500)`
   - **Component**: `--btn-bg: var(--color-accent)`
3. **Fluid Typography & Spatial Scale**:
   - Use `clamp()` for fluid headings and a 4px/8px spacing scale (`--space-1: 0.25rem` to `--space-12: 3rem`).
4. **Atomic Components & Theme Parity**:
   - Implement `hover`, `active`, `focus-visible`, `disabled`, and `loading` states with `[data-theme='dark']` parity.

```css
:root {
  --color-bg-canvas: #ffffff;
  --color-text-primary: #0f172a;
  --color-accent: #2563eb;
  --color-border: #e2e8f0;
  --radius-md: 0.5rem;
  --space-2: 0.5rem;
  --space-4: 1rem;
}

[data-theme='dark'] {
  --color-bg-canvas: #090d16;
  --color-text-primary: #f8fafc;
  --color-accent: #3b82f6;
  --color-border: #1e293b;
}

.btn-primary {
  background: var(--color-accent);
  color: #ffffff;
  padding: var(--space-2) var(--space-4);
  border-radius: var(--radius-md);
  transition: background 150ms ease, transform 100ms ease;
}
.btn-primary:focus-visible {
  outline: 2px solid var(--color-accent);
  outline-offset: 2px;
}
```

## 4. Efficiency, Effectiveness & Creativity
- **Zero-Reload Theme Switching**: Keep all theme tokens on `:root` / `[data-theme='dark']` so switching themes is an instant CSS variable swap.
- **Compound Component API**: Export composable primitives (`<Card><Card.Header /><Card.Body /></Card>`) instead of monolithic prop-heavy components (`title`, `subtitle`, `footerText`, `showBorder`).

## 5. Verification Gates & Quality Standards
- **Contrast & Focus Gate**: Verify WCAG 2.2 AA contrast (`>= 4.5:1` body, `>= 3:1` large text) in both light and dark modes, and confirm `:focus-visible` rings are visible on all interactive elements.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Hardcoding hex colors inside component markup instead of referencing semantic CSS variables.
- **Edge Case**: Missing token in legacy consumers—provide safe fallbacks (`var(--color-accent, #2563eb)`).
