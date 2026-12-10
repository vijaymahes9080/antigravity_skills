---
name: design-prototype
description: Generate and compare alternative visual directions and component prototypes. Use when exploring design options (e.g. Minimalist vs Bento vs Data-Dense) before committing to implementation.
---

# Master Design Prototyping & Visual Direction Exploration

## 1. Intended Role & Domain
- **Primary Domain**: Rapid UI Prototyping & Aesthetic Direction Exploration
- **Target Roles**: Product Designer, Design Engineer
- **Architectural Layer**: Pre-Implementation Concept & Visual Direction Layer

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "explore design options", "prototype layout", "compare visual directions", "bento vs minimalist".
- **Contextual Inferences**: Early-stage feature or dashboard design where the visual archetype is undecided.
- **Explicit Exclusions**:
  - Surgical CSS polish on an approved design -> use `/design-polish`.
  - Pre-merge production review -> use `/design-review`.
  - Accessibility compliance audit -> use `/design-audit`.

## 3. Real-Time Execution & Research Workflow

### Step 1 - Select Contrasting Archetypes
Pick **at least two** contrasting directions from the 5-Archetype Matrix:
| Archetype | Characteristics | Best Suited For |
|---|---|---|
| **1. Minimalist Editorial** | Generous whitespace, serif/sans contrast, 1px dividers, muted palette | Knowledge bases, long-form reading, executive summaries |
| **2. Bento Grid Modular** | Rounded cards, asymmetric spans, clear hierarchy, micro-telemetry | Product landing pages, feature overviews, portfolios |
| **3. Data-Dense Console** | Monospace metrics, compact rows, high density, keyboard shortcuts | DevTools, observability dashboards, trading desks |
| **4. Glass & Depth Material** | Translucent layers, backdrop blur, ambient shadows, vibrant accents | macOS/iOS-style productivity & multimedia apps |
| **5. High-Contrast Bold** | Vivid color blocks, strong borders, assertive sans, sharp corners | Fintech, creative agencies, bold consumer apps |

### Step 2 - Scaffold Lightweight Side-by-Side Prototypes
Build self-contained HTML/React prototype views using semantic CSS variables so the user can compare them directly. Use `search_web` if needed to reference modern layout patterns or domain-specific UI conventions, and check `git status --short` to keep prototypes isolated from production routes.

### Step 3 - Trade-Off Evaluation & Consensus Gate
Score each prototype on **Information Density**, **Visual Ergonomics**, **Brand Alignment**, and **Implementation Cost**, then confirm the chosen direction before production engineering.

## 4. Efficiency, Effectiveness & Creativity
- **Real Content, Not Lorem Ipsum**: Populate prototypes with realistic domain labels and numbers so density and truncation issues surface immediately.
- **Token-Swappable Skeleton**: Structure prototypes with CSS custom properties so winning elements can be promoted directly into `/design-init`.

## 5. Verification Gates & Quality Standards
- **Distinctness Check**: The two prototypes must differ in layout structure and visual hierarchy, not just background color.
- **User Sign-Off**: Explicit selection of one direction before writing production components.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern — Over-Engineering Prototypes**: Do not wire up full backend APIs or complex state machines during visual exploration.
- **Edge Case — Multi-Project Workspaces**: If designing multiple sites in one workspace, enforce distinct layout architectures per `multi-project-anti-cloning.md`.

## Master-Level Verification Gates
- **Distinct Direction Gate**: Ensure each prototype explores a genuinely different layout architecture, information density, and visual mood.
- **Decision Criteria Gate**: Present clear trade-offs (ergonomics, scanability, implementation cost) so the user can select a direction with confidence.

## Anti-Patterns to Avoid
- **Cosmetic Clones**: Generating three prototypes that only swap accent colors while keeping the exact same layout.
