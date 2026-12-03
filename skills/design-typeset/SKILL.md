---
name: design-typeset
description: Review and enhance typography - font pairings, text hierarchy, scale ratios, line length, leading, and multilingual support. Use when improving reading ergonomics, fixing typographic inconsistencies, or establishing a new type system.
---

# Master Design Typeset & Typographic Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Typography Architecture, Reading Ergonomics & Multilingual Script Support
- **Target Roles**: Design Engineer, Frontend Architect, Editorial UI Designer
- **Architectural Layer**: Typographic Scale, Font Loading & CSS Text Rendering Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "fix typography", "font pairing", "type scale", "improve readability", "multilingual fonts", "Indic/CJK/Arabic typography".
- **Contextual Inferences**: Cramped text blocks, inconsistent heading hierarchy, FOIT/FOUT font flicker, or clipped non-Latin vowel markers.
- **Explicit Exclusions**:
  - Full design system initialization -> use `/design-init`.
  - Color contrast remediation alone -> use `/design-colorize`.
  - Component spacing polish -> use `/design-polish`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Query Curated Font Pairing Intelligence & Audit Existing Fonts
```bash
python "$HOME/.gemini/config/skills/frontend-ui-ux-intelligence/scripts/search.py" "<product-keywords>" --domain typography
rg -n "font-family|@font-face|fonts.googleapis.com" src/ 2>$null
```
Use `search_web` to verify variable font weights or Google Fonts CSS2 API parameters (`&display=swap`).

### Step 2 - Modular Scale & Ergonomics Calibration
Select a scale ratio suited to the product:
- **Major Second (`1.125`)**: Dense data tables, dev consoles, enterprise dashboards.
- **Minor Third (`1.200`)**: Balanced SaaS apps and product interfaces.
- **Major Third (`1.250`) / Perfect Fourth (`1.333`)**: Editorial & marketing heroes.

Apply reading ergonomics:
- **Measure**: `45ch–75ch` (`max-width: 65ch`) for body copy.
- **Leading**: Display `1.1–1.2`, Subheadings `1.25–1.35`, Body `1.5–1.6`, Tables/Code `1.35–1.45`.
- **Tracking & Wrapping**: `-0.02em` on large headings; `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs.

### Step 3 - Multilingual & Non-Latin Fallbacks
```css
font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Noto Sans Tamil', 'Noto Sans', sans-serif;
```
For Indic scripts (e.g., Tamil), increase `line-height` by ~15% (`1.7`) to prevent clipping upper/lower vowel markers.

## 4. Efficiency, Effectiveness & Creativity
- **Variable Fonts + `font-display: swap`**: Load a single variable font file to cover weights `400–700` while preventing invisible text (FOIT).
- **Tabular Numerals**: Apply `font-variant-numeric: tabular-nums` on dashboards, prices, and timers so digits never jitter.

## 5. Verification Gates & Quality Standards
- **Zero FOIT**: `font-display: swap` verified in `@font-face` or Google Fonts URL (`&display=swap`).
- **Orphan & Overflow Check**: Headings wrap cleanly without single-word orphans or horizontal overflow on `375px` mobile.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Too Many Font Families**: Never exceed 2 distinct families (plus 1 monospace if needed for code/metrics).
- **Edge Case — Tight `line-height` on Multi-Line Headings**: Never use `line-height: 1.0` on wrapped headings with descenders (`g`, `y`, `p`).
