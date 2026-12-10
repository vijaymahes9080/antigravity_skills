---
name: design-colorize
description: Audit and optimize color palettes, semantic token relationships, dark mode parity, and WCAG contrast. Use when refining branding, adjusting color mood, or fixing low-contrast text.
---

# Master Design Colorize & Palette Architecture

## 1. Intended Role & Domain
- **Primary Domain**: Color Systems, Semantic Tokenization & WCAG 2.2 Contrast Engineering
- **Target Roles**: Design Systems Engineer, Frontend Engineer, Brand Designer
- **Architectural Layer**: CSS Custom Properties, Theme Tokens & Accessibility Contrast Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "fix color contrast", "dark mode parity", "semantic color tokens", "brand palette", "replace raw hex codes".
- **Contextual Inferences**: Low-contrast text, naive dark mode inversions, or scattered hardcoded hex values across components.
- **Explicit Exclusions**:
  - Initial project scaffold -> use `/design-init`.
  - Typographic scale adjustments -> use `/design-typeset`.
  - Full UI code compliance audit -> use `/design-audit`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Curated Palette Discovery & Raw Hex Audit
```bash
python "$HOME/.gemini/config/skills/frontend-ui-ux-intelligence/scripts/search.py" "<keywords>" --domain color
rg -n "#[0-9a-fA-F]{3,8}" src/ 2>$null
```
Use `search_web` to verify WCAG 2.2 contrast ratios or `oklch()` browser support when tuning brand palettes.

### Step 2 - Three-Tier Semantic Token Architecture
1. **Primitives**: `slate-50`..`slate-950`, `blue-500`..`blue-900`.
2. **Semantic Tokens**: `--bg-canvas`, `--bg-surface`, `--text-primary`, `--text-secondary`, `--border-subtle`, `--brand-primary`.
3. **Component Tokens**: `--button-primary-bg: var(--brand-primary)`.

### Step 3 - Dark Mode Parity & WCAG 2.2 Contrast
- **Avoid Pure Black (`#000000`)**: Use deep tinted neutrals (`#090d16` / `hsl(222, 47%, 6%)`) and step surface lightness upward (`10%`, `14%`, `18%`) for elevation.
- **Desaturate Accents**: Reduce saturation by `10–15%` in dark mode to prevent visual glare.
- **Contrast Floor**: Body text `>= 4.5:1` (AA) / `>= 7:1` (AAA); UI borders & icons `>= 3:1`.

## 4. Efficiency, Effectiveness & Creativity
- **Grep Raw Hexes**: Quickly locate untokenized colors:
  ```bash
  rg -n "#[0-9a-fA-F]{3,8}" src/
  ```
- **OKLCH / HSL Manipulation**: Define palettes in `hsl()` or `oklch()` so perceptual lightness stays consistent across hues.

## 5. Verification Gates & Quality Standards
- **Zero Raw Hexes in Components**: All component styles reference semantic CSS variables or Tailwind theme tokens.
- **Contrast Ledger**: Both Light and Dark modes pass WCAG 2.2 AA (`>= 4.5:1` text, `>= 3:1` UI).

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — `filter: invert(1)` Dark Mode**: Never invert the whole page; it ruins images, shadows, and brand hues.
- **Edge Case — Disabled State Contrast**: While WCAG exempts disabled controls, keep them legible enough to remain recognizable.

## Master-Level Verification Gates
- **WCAG Contrast Gate**: Verify ≥ 4.5:1 for normal text and ≥ 3:1 for large text/UI components across both light and dark themes.
- **Semantic Token Parity Gate**: Ensure all surface, border, text, and status colors map to semantic CSS custom properties rather than hardcoded hex values.

## Anti-Patterns to Avoid
- **Inverted Dark Mode**: Pure `#000000` backgrounds with `#FFFFFF` text causing halation; use elevated dark surfaces (`#0B0F17`–`#161B22`).
- **Color-Only State**: Communicating errors or status solely via red/green without icons or text labels.
