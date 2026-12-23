# WAI-ARIA Authoring Patterns, Focus Traps & Live Regions

Automated scanners (`axe-core`, Lighthouse) detect only ~30–40% of real accessibility defects. The remaining failures live in keyboard state machines, focus restoration, and live-region timing.

## 1. Modal Dialogs & Drawers (Native `<dialog>` First)

- **Prefer Native `<dialog>.showModal()`**: Grants built-in top-layer rendering, `Escape` dismissal, `::backdrop`, and automatic inertness on background content—eliminating fragile JS focus-trap loops.
- **Custom React/ARIA Dialog Checklist**:
  1. Container uses `role="dialog"` + `aria-modal="true"` + `aria-labelledby` pointing to visible heading.
  2. Sibling app root carries the native HTML `inert` attribute while modal is open so screen-reader virtual cursors cannot escape into background DOM.
  3. On open, move focus to the first meaningful interactive element (or dialog container `tabIndex={-1}` if top content is a long alert).
  4. On close, **restore focus** to the exact trigger element that opened the dialog (never drop focus to `document.body`).

## 2. Live Regions (`aria-live`) Race Conditions

- **Pre-Mount Rule**: An `aria-live="polite"` or `role="status"` container **must already exist in the DOM before text is injected into it**. Mounting `<div role="status">Saved!</div>` dynamically in a single render often fails to announce in NVDA/JAWS/VoiceOver.
- **Polite vs Assertive**: Reserve `role="alert"` (`aria-live="assertive"`) strictly for urgent errors/session-timeout warnings. Use `role="status"` (`aria-live="polite"`) for toast confirmations and search result counts (`"14 results found"`).

## 3. High-Failure Interactive Widgets (APG Keyboard Contract)

| Widget | Mandatory Keyboard Map | Classic Implementation Bug |
|---|---|---|
| **Tabs** | `Tab` enters active tab only; `ArrowLeft`/`ArrowRight` moves between tabs (`roving tabindex`); `Home`/`End` jumps ends | Making every tab `tabindex="0"` (forces user to Tab through 8 tabs to reach panel content) |
| **Combobox / Autocomplete** | `ArrowDown`/`ArrowUp` highlights options using `aria-activedescendant`; `Enter` selects; `Escape` closes | Moving DOM focus out of the `<input>` into the listbox (breaks typing mid-filter) |
| **Menu / Dropdown** | `Enter`/`Space` opens; `ArrowDown`/`ArrowUp` cycles `menuitem`s; `Escape` closes & restores focus to trigger | Using `role="menu"` for site navigation links (use `<nav>` + `<ul>` disclosure buttons instead) |
| **Icon-Only Toggle** | Visible label via `aria-label` + dynamic `aria-pressed="true\|false"` (keep verb static, e.g., `"Mute audio"` rather than flipping `"Mute"`/`"Unmute"` + `aria-pressed`) | Flipping both the `aria-label` text AND `aria-pressed`, causing `"Unmute, pressed"` double-negatives |

## 4. Screen Reader & Motion Safeguards

- Wrap non-essential transitions and parallax in `@media (prefers-reduced-motion: reduce)` and respect `@media (forced-colors: active)` (use `currentColor` for inline SVG icons and `transparent` outlines rather than removing borders so Windows High Contrast mode preserves control boundaries).
