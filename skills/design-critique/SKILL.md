---
name: design-critique
description: Aesthetic and ergonomic critique of an interface - visual hierarchy, spacing rhythm, color mood, typography, motion, and cognitive load. Use to identify why a UI feels clumsy, generic, or visually cluttered, and to eliminate AI-generated anti-patterns.
---

# Master Design Critique & Aesthetic Evaluation

## 1. Intended Role & Domain
- **Primary Domain**: UI/UX Aesthetic Evaluation & Ergonomic Critique
- **Target Roles**: Design Director, Staff Product Designer, Design Engineer
- **Architectural Layer**: Layer 2 (Evaluation & Aesthetic Direction)

Articulate *why* a design feels unbalanced, clumsy, or template-generated, and prescribe concrete, actionable visual improvements.

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "design critique", "why does this UI look generic", "evaluate visual hierarchy", "fix spacing/color mood", "remove AI slop from UI".
- **Contextual Inferences**: An interface is functionally working but looks amateurish, generic, or visually cluttered.
- **Explicit Exclusions**:
  - Objective WCAG / HTML semantics / Core Web Vitals audit -> use `design-audit`.
  - Pre-merge release gate -> use `design-review`.
  - Applying surgical CSS micro-fixes -> use `design-polish`.

## 3. Real-Time Execution & Research Workflow

### Step 1: Gather Live Visual & Product Context
1. Inspect the target screenshot, live URL, or component source code.
2. Probe the workspace for `design-system.md`, `tailwind.config.*`, or `globals.css` to understand existing tokens and constraints:
   ```powershell
   Get-ChildItem -Path . -Include "design-system.md","DESIGN.md","tailwind.config.*" -Recurse -Depth 3 -ErrorAction SilentlyContinue
   ```
3. Identify the product persona (e.g., developer tool, fintech, editorial, luxury consumer) and brand constraints.

### Step 2: Six-Dimensional Critique Matrix
1. **Visual Hierarchy & Focal Clarity**: Is there exactly one primary visual anchor per viewport? Do secondary elements defer to the primary CTA? Does the layout support F-pattern or Z-pattern scanning?
2. **Spacing Rhythm & Spatial Geometry**: Are increments strictly on a 4px/8px scale? Are asymmetrical icons optically balanced? Does whitespace separate distinct Gestalt groups?
3. **Color Harmony & Emotional Register**: Does the palette establish an intentional mood rather than generic blue/purple? Is accent color restricted to interactive focal points (max 1 dominant + 1 semantic)? Are surfaces elevated via lightness steps and `1px` borders?
4. **Typography & Information Hierarchy**: Is there expressive contrast between Display and Body? Are line-heights calibrated (`1.4–1.6` body, `1.1–1.2` headings)? Are weights semantic?
5. **Motion, Physics & Feedback**: Do transitions communicate spatial continuity at `150–250ms` (`cubic-bezier(0.16, 1, 0.3, 1)`) rather than sluggish `500ms` decorative motion?
6. **Cognitive Load & Progressive Disclosure**: Are advanced options tucked into contextual disclosures, drawers, or secondary tabs?

### Step 3: Eliminate AI-Generated Anti-Patterns
| AI Anti-Pattern | Craft Replacement |
|---|---|
| **Purple/Indigo Gradient Hero** | Solid high-contrast surface with crisp typographic hierarchy or architectural grid |
| **8-Card Equal Weight Feature Grid** | Asymmetrical bento grid highlighting 1–2 flagship features with supporting telemetry |
| **Heavy Drop Shadows on White Cards** | `1px` border (`rgba(0,0,0,0.08)`) with minimal `2px` soft blur |
| **Indiscriminate Glassmorphism** | Crisp solid surfaces; reserve backdrop blur for floating nav/modals only |
| **Generic Stock Vector Graphics** | Real product screenshots, interactive telemetry widgets, or clean typographic focal points |

### Step 4: Deliver Before / After Prescriptions
```markdown
### Critique Item: [Dimension Name] - [Issue Summary]
- **Current State (Before)**: Generic centered card with `#6366f1` gradient and equal-weight action buttons.
- **Root Diagnosis**: Lacks visual hierarchy, looks template-produced, confuses primary vs secondary intent.
- **Elevated Prescription (After)**: Flat neutral background `#0f172a`, bold left-aligned heading with `font-feature-settings: "cv02"`, solid primary button `#3b82f6`, ghost secondary button with subtle border.
```

## 4. Efficiency, Effectiveness & Creativity
- **Prioritized Triage**: Group findings into **Critical Visual Deficiencies** (hierarchy/credibility), **Moderate Enhancements** (layout/typography/contrast), and **High-Craft Polish** (optical nudges/depth).
- **Squint Test Heuristic**: Mentally blur the UI at 50% zoom—if the primary CTA and headline do not immediately separate from background noise, hierarchy has failed.
- **Cross-References**: Pair with `frontend-ui-ux-intelligence` for curated palettes/font pairings, `design-prototype` for exploring alternatives, and `design-polish` for execution.

## 5. Verification Gates & Quality Standards
- [ ] Every critique item includes **Before**, **Root Diagnosis**, and **After** (concrete CSS/token prescription).
- [ ] Zero vague feedback ("make it pop", "looks off"); every note cites a specific dimension and measurable fix.
- [ ] All AI-generated anti-patterns identified and replaced with domain-appropriate craft.

## 6. Anti-Patterns & Edge Cases
- **Subjective Nitpicking Without Rationale**: Never critique a color or font without tying it to user ergonomics, brand persona, or hierarchy.
- **Ignoring Functional Constraints**: Never prescribe a visual change that breaks accessibility contrast or hides critical operational telemetry.
