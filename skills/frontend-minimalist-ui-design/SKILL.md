---
name: frontend-minimalist-ui-design
description: Clean editorial-style interfaces. Warm monochrome palette, typographic contrast, flat bento grids, muted pastels. No gradients, no heavy shadows.
---

# Master Utilitarian Minimalism & Editorial UI Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Frontend UI Architecture & Editorial Minimalist Design
- **Target Roles**: Principal Frontend Engineer, Design Engineer, Editorial UI Architect
- **Architectural Layer**: Layer 2 (Specialized Visual & Component Systems)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "minimalist UI", "editorial design", "warm monochrome", "bento grid", "document-style interface", "Notion-like / Linear-like clean UI".
- **Contextual Inferences**: Workspaces, documentation portals, productivity apps, minimalist SaaS landing pages, or portfolios requiring quiet sophistication.
- **Explicit Exclusions**:
  - Do NOT use for loud, neon, cyberpunk, 3D glassmorphic, or heavy-gradient marketing pages.
  - Do NOT use for backend-only tasks.

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Environment & Constraint Probe
Before writing markup, check `package.json` and `tailwind.config.*` (or CSS files) to verify installed font packages, icon libraries, and any existing tokens.
Strictly enforce negative constraints (banned elements):
- **No** `Inter`, `Roboto`, or `Open Sans`.
- **No** thin-line generic icon sets (`Lucide`, `Feather`, `Heroicons`); use `Phosphor Icons (Bold/Fill)` or `Radix UI Icons`.
- **No** Tailwind heavy shadows (`shadow-md`, `shadow-lg`, `shadow-xl`), primary-colored hero backgrounds, gradients, neon colors, or 3D glassmorphism.
- **No** `rounded-full` on large containers, cards, or primary buttons.
- **No** emojis anywhere in code, markup, headings, or alt text.
- **No** placeholder cliches (`John Doe`, `Acme Corp`, `Lorem Ipsum`, `Elevate`, `Seamless`, `Unleash`, `Next-Gen`, `Game-changer`, `Delve`).

### Step 2: Apply Typographic Architecture
- **Primary Sans-Serif (Body, UI, Buttons)**: `'SF Pro Display', 'Geist Sans', 'Helvetica Neue', 'Switzer', sans-serif`.
- **Editorial Serif (Hero Headings & Quotes)**: `'Lyon Text', 'Newsreader', 'Playfair Display', 'Instrument Serif', serif` with tight tracking (`letter-spacing: -0.02em` to `-0.04em`) and `line-height: 1.1`.
- **Monospace (Code, `<kbd>`, Metadata)**: `'Geist Mono', 'SF Mono', 'JetBrains Mono', monospace`.
- **Text Colors**: Off-black charcoal `#111111` or `#2F3437` (never `#000000`) with `line-height: 1.6`; secondary muted gray `#787774`.

### Step 3: Apply Warm Monochrome + Spot Pastel Palette
- **Canvas**: `#FFFFFF` or Warm Bone `#F7F6F3` / `#FBFBFA`.
- **Surface (Cards)**: `#FFFFFF` or `#F9F9F8`.
- **Borders / Dividers**: `1px solid #EAEAEA` or `rgba(0,0,0,0.06)`.
- **Spot Pastels (Tags & Inline Code only)**:
  - Pale Red: `#FDEBEC` (Text: `#9F2F2D`)
  - Pale Blue: `#E1F3FE` (Text: `#1F6C9F`)
  - Pale Green: `#EDF3EC` (Text: `#346538`)
  - Pale Yellow: `#FBF3DB` (Text: `#956400`)

### Step 4: Build Component Specifications & Motion
- **Bento Grids**: Asymmetrical CSS Grid, `border: 1px solid #EAEAEA`, `border-radius: 8px`–`12px`, `24px`–`40px` padding.
- **Primary CTA**: Solid `#111111` bg, `#FFFFFF` text, `4px`–`6px` radius, no shadow, `:active` `scale(0.98)`.
- **Accordions**: No container boxes; `border-bottom: 1px solid #EAEAEA`, sharp `+`/`-` toggle.
- **Keystrokes**: `<kbd>` with `1px solid #EAEAEA`, `4px` radius, `#F7F6F3` bg, monospace font.
- **Motion**: `IntersectionObserver` scroll-entry (`translateY(12px)` + `opacity: 0` -> `600ms cubic-bezier(0.16, 1, 0.3, 1)`), staggered `calc(var(--index) * 80ms)`, `transform`/`opacity` only.

## 4. Efficiency, Effectiveness & Creativity
- **Macro-Whitespace First**: Start every section with `py-24` or `py-32` and constrain reading width to `max-w-4xl` or `max-w-5xl` before placing any components.
- **Subtle Depth Without Clutter**: Use `opacity: 0.03` warm radial light spots or `opacity: 0.04` warm grain overlays on desaturated photography (`https://picsum.photos/seed/{context}/1200/800` when real assets are unavailable).
- **Automated Ban-Check**: Run a quick PowerShell scan on modified files to catch banned fonts or heavy shadows:
  ```powershell
  Select-String -Path "src/**/*.{tsx,jsx,css}" -Pattern "shadow-md|shadow-lg|shadow-xl|Inter|Roboto|Open Sans"
  ```

## 5. Verification Gates & Quality Standards
- [ ] Zero banned fonts (`Inter`, `Roboto`, `Open Sans`), zero emojis, zero heavy shadows, zero gradients.
- [ ] Every card and divider uses `1px solid #EAEAEA` (or `rgba(0,0,0,0.06)`).
- [ ] Animations use exclusively `transform` and `opacity` (no layout-thrashing properties).
- [ ] Contrast ratio >= 4.5:1 for all body text (`#111111`/`#2F3437` on `#FFFFFF`/`#F7F6F3`).

## 6. Anti-Patterns & Edge Cases
- **Flat Empty Sections**: Never leave hero or feature sections completely barren; add subtle geometric line patterns, low-opacity imagery, or editorial typography contrast.
- **Scroll Listener Jank**: Never use `window.addEventListener('scroll')` for reveal animations; always use `IntersectionObserver`.
