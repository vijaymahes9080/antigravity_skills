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
| **Browsers** | `--browser chromium\|firefox\|webkit\|msedge` | Cross-engine validation |

## 3. Evergreen 2026–2040 Habits
1. Re-run `snapshot` after any navigation, form submit, or dialog toggle—refs expire when the DOM updates.
2. Read only targeted sections of snapshot files instead of piping full pages into LLM context.
3. Clean up temporary artifacts (`.playwright/`) or add them to `.gitignore` before committing.
