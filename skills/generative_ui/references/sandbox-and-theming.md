# Sandboxed HTML Widgets, CSP & Host Theme Contract

Antigravity Generative UI artifacts execute inside a sandboxed iframe with a strict Content Security Policy (CSP) and dynamic host CSS variables.

## 1. Strict CSP & Dependency Rules

- **Only Allowlisted External Script**:
  ```html
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  ```
- **Blocked CDNs**: `unpkg.com`, `cdn.jsdelivr.net`, `cdnjs.cloudflare.com`, Google Fonts stylesheets, and external icon/chart libraries (Chart.js, D3, Three.js, Mermaid CDN) fail silently or throw CSP errors. Implement charts, node diagrams, and physics simulations using self-contained inline `<svg>`, `<canvas>`, and vanilla JS/TS-free ES2022+.

## 2. Host CSS Custom Property Contract

The host runtime injects semantic variables on `:root` and switches theme polarity dynamically (adding/removing `.light` on `document.documentElement`). **Never redeclare `:root { --background: ... }`**, or you freeze the widget to a single theme.

| CSS Variable | Semantic Surface / Role | Usage Example |
|---|---|---|
| `--background` | Full-pane standalone page background | `bg-[var(--background)]` on `<body>` for artifact-only views |
| `--content` | Secondary reading/content surface | Subtle section wells inside large dashboards |
| `--card` | Elevated card / inline widget surface | `bg-[var(--card)]` for inline `<agent-embed>` containers |
| `--sidebar` | Navigation rail / control dock surface | Left filter/control panel on wide artifacts |
| `--border` | Hairline dividers and card strokes | `border-[var(--border)]` |
| `--foreground` | Primary high-contrast body/heading ink | `text-[var(--foreground)]` |
| `--muted-foreground` | Secondary captions, axis labels, hints | `text-[var(--muted-foreground)]` |
| `--placeholder` | Subtle input hints / empty slots | `placeholder:text-[var(--placeholder)]` |
| `--primary` / `--primary-foreground` | Active buttons, selected tabs, highlights | `bg-[var(--primary)] text-[var(--primary-foreground)]` |
| `--secondary` / `--secondary-foreground` | Secondary pills, inactive tabs | `bg-[var(--secondary)] text-[var(--secondary-foreground)]` |
| `--accent` | Focus rings, interactive sliders, badges | `accent-[var(--accent)]` |

## 3. Zero-Trust DOM & XSS Hygiene

Even inside self-contained artifacts, generated widgets often display user prompts, JSON payloads, or URL parameters:
- **Never concatenate strings into `innerHTML` or SVG markup strings** when rendering dynamic labels. Build DOM nodes with `document.createElement` / `document.createElementNS('http://www.w3.org/2000/svg', ...)` and set `.textContent`.
- **Keyboard Accessibility**: Custom interactive SVG nodes or canvas hitboxes must expose keyboard-reachable `<button>` controls or `<g tabindex="0" role="button">` handlers with visible focus outlines (`focus-visible:outline-2`).
