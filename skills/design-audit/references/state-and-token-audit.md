# Interactive State Completeness & Design Token Audit

## 1. The 9-State Component Stress Matrix

Never sign off a screen or component library after inspecting only populated happy-path data. Every interactive surface must handle all nine states cleanly:

| # | State | Mandatory Verification Check | Common Production Bug |
|---|---|---|---|
| 1 | **Default** | Visual hierarchy, baseline alignment, readable measure (`55–75ch`) | Missing label association or unaligned baselines in mixed icon+text rows |
| 2 | **Hover** | Subtle affordance shift (`@media (hover: hover)`) | Sticky `:hover` states on mobile touch screens |
| 3 | **Active / Pressed** | Immediate tactile feedback (`translateY(1px)` or background step) | Missing feedback during slow network transitions |
| 4 | **Focus-Visible** | High-contrast ring (`>= 2px`, `>= 3:1` contrast, `outline-offset: 2px`) | `outline: none` or clipped focus ring inside `overflow-hidden` container |
| 5 | **Disabled** | Lowered affordance + `disabled` or `aria-disabled="true"` | Submitting via `Enter` key still triggers disabled form |
| 6 | **Loading / Skeleton** | Dimension-matched skeleton (`aria-busy="true"`, `prefers-reduced-motion` static fallback) | Layout jump when 120px skeleton swaps for 260px card |
| 7 | **Empty (0 items)** | Clear explanation + single primary recovery CTA | Blank white table body or `"undefined"` count badge |
| 8 | **Error / Partial Failure** | Actionable error copy + retry path + preserved user input | Full-page crash or wiped form fields on 422/500 response |
| 9 | **Overflow / Boundary** | Tested with 1-char names, 80-char unbreakable tokens, `99,999+` badges, RTL text | Flexbox row breaks because `min-w-0` was omitted on flex child |

## 2. Flexbox & Grid Truncation Survival Rules

- **Flex Child Overflow**: A flex item defaults to `min-width: auto`, meaning `truncate` (`text-overflow: ellipsis`) fails silently unless the flex child carries `min-w-0` (or `min-width: 0`).
- **Unbreakable Strings (URLs, Hashes, Emails)**: Apply `overflow-wrap: anywhere` (or Tailwind `wrap-anywhere`) inside narrow cards and table cells so long tokens wrap instead of forcing horizontal scroll at `320px`.
- **Tabular Numerals**: Metrics, prices, timers, and table columns must declare `font-variant-numeric: tabular-nums` (`tabular-nums`) so live counters do not jitter horizontally on tick.

## 3. Token & Dark-Mode Parity Checklist

1. **Zero Raw Hex / Magic Spacing in Components**: Flag `#3b82f6`, `bg-slate-900`, or `p-[13px]` outside token definitions (`@theme` in Tailwind v4 or CSS custom properties).
2. **Dark-Mode Elevation Inversion**: Dark UI relies on subtle surface luminance steps + `1px` crisp borders (`color-mix(in oklch, var(--foreground) 12%, transparent)`) rather than heavy drop shadows.
3. **Color-Blind & Print Safety**: Never encode status (error, warning, success, trend direction) by hue alone—pair with iconography, border style, or explicit text labels.
4. **Locale & Hydration Parity**: Never format dates/currencies directly in SSR render paths without pinning `timeZone` / `locale` or deferring client-local formatting to avoid React hydration mismatches.
