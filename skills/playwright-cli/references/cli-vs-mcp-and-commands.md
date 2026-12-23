# Playwright CLI vs. MCP & Complete Command Matrix

## 1. Token-Efficiency Benchmark (Multi-Step Agent Flows)
| Metric | Playwright MCP (`@playwright/mcp`) | Playwright CLI (`@playwright/cli`) |
| :--- | :--- | :--- |
| **Upfront Schema Cost** | ~3,400–3,600 tokens (~25+ tool schemas) | ~68 tokens (compact skill entry) |
| **State Storage** | Inline inside LLM context window | Local disk (`.playwright/snapshots/`) |
| **Per-Action Return** | ~800+ tokens (full accessibility tree) | Short file path + minimal confirmation |
| **Long-Flow Scaling** | Compounding context bloat & early compaction | Flat, controlled token growth (4–10× savings) |

## 2. Core Command Reference
| Category | Command | Purpose |
| :--- | :--- | :--- |
| **Session** | `open <url> [--headed]` | Launch/navigate persistent daemon browser |
| **Navigation** | `goto <url>`, `reload`, `back`, `forward` | Move across routes inside active session |
| **Perception** | `snapshot` | Write YAML accessibility tree with short refs (`e1`, `e2`...) to disk |
| **Visuals** | `screenshot [--path <file>]` | Save PNG capture to disk without base64 context bloat |
| **Interaction** | `click <ref>`, `fill <ref> <text>`, `type <ref> <text>`, `press <key>`, `hover <ref>`, `select <ref> <val>`, `check <ref>`, `uncheck <ref>`, `drop <src> <target>` | Deterministic ref-based actions |
| **Locator Tooling** | `highlight <ref>`, `generate-locator <ref>` | Visually highlight element & emit durable Playwright locator code |
| **Debugging** | `console`, `network`, `eval <js>` | Inspect runtime errors, requests, or targeted DOM properties |
| **Tabs & Sessions** | `--session <name>`, `tab-list`, `tab-select <idx>` | Isolate multi-role auth cookies and manage OAuth/popup windows |
| **Browsers** | `--browser chromium\|firefox\|webkit\|msedge` | Cross-engine validation |

## 3. 2026–2040 Agentic Browser Failure Modes & Fixes

### React 19 Streaming SSR & Hydration Stale-Ref Invalidation
In React 19 / Next.js streaming SSR apps, `<Suspense>` shells render interactive-looking DOM nodes *before* client hydration completes or stream replacement nodes moments later:
- **Symptom**: `click e14` succeeds on the SSR HTML shell with zero effect (dead handler), or throws `Ref e14 not found / detached` when a Suspense boundary resolves mid-turn.
- **Fix**: After `open` or `goto`, poll `playwright-cli network` / `snapshot` until streaming chunks settle, or check interactive readiness (`eval "document.readyState"`) before acting. Always re-run `snapshot` immediately after any route transition, tab switch, modal open, or streaming filter update.

### PowerShell 5.1 Quoting Traps vs. POSIX Bash
On Windows PowerShell 5.1, passing JS expressions or CSS/JSON strings to `eval` or `fill` behaves differently than bash:
- **Trap 1 (Backticks & `$`)**: Double-quoted PowerShell strings expand `$env` / `$el` and interpret `` ` `` as an escape character, corrupting JS template literals and `$` selectors.
- **Trap 2 (Nested Quotes Stripped)**: Passing `playwright-cli eval "document.querySelector('canvas').width"` often loses inner quotes when forwarded to Node's `argv`.
- **Fix**: Wrap outer arguments in **single quotes** where no variable expansion is needed, or store complex scripts in a tiny temp `.js` helper / escape inner quotes cleanly:
  ```powershell
  # Safe PowerShell 5.1 pattern (single-quoted outer, double-quoted inner JS)
  playwright-cli eval '(() => { const c = document.querySelector("canvas"); return c ? [c.width, c.height] : null; })()'
  ```

### Shadow DOM, Iframes & Non-DOM WebGL/Canvas Surfaces
- Standard accessibility `snapshot` trees flatten open Shadow DOM but cannot inspect inside opaque `<canvas>` WebGL/WebGPU renderers or cross-origin payment `<iframe>` barriers.
- For `<canvas>` / 3D scenes, pair `playwright-cli console` (catching `webglcontextlost` / `device.lost`) with `screenshot` visual inspection and an `eval` probe reading canvas dimensions or center-pixel luminance (`getImageData` / `readPixels` on `preserveDrawingBuffer: true` dev builds).
- For multi-tab OAuth popups or payment redirects, run `tab-list` and `tab-select <index>` explicitly—the daemon stays pinned to the opener tab unless switched.

## 4. Evergreen Session Habits
1. Re-run `snapshot` after any navigation, form submit, or dialog toggle—refs expire whenever the DOM reconciles.
2. Read only targeted line ranges of `.playwright/snapshots/*.yaml` instead of piping full pages into LLM context.
3. Scrub `.playwright/` temp artifacts and never commit session snapshots containing user tokens.
