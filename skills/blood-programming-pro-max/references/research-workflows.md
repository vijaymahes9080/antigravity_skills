# Primary-Source Research Workflows Reference

## 1. Evidence Hierarchy (Highest to Lowest)

1. **Local installed compiler & passing tests** (`blood --version`, `blood check`, `blood test`, `blood run`)
2. **Version-matched built-in guides & `blood map --sig`**
3. **Official bundled skill** (`skills/blood/SKILL.md` in `anomalyco/blood`)
4. **Passing official examples & docs** (`examples/`, `docs/`, `releases`)
5. **Secondary blog posts, videos, or summaries** (always cross-check against 1–4!)

Never treat Rust/Java/C documentation or unverified training memory as evidence
for Blood syntax or semantics.

## 2. Claim Classification Taxonomy

Tag every technical claim in research reports with one of four labels:

| Status Tag | Meaning |
| :--- | :--- |
| **`[IMPLEMENTED]`** | Verified in compiler source, passing example, or live local run |
| **`[DOCUMENTED]`** | Stated in official docs/guides, not independently executed in this session |
| **`[EXPERIMENTAL]`** | Explicit pre-alpha/experimental flag, platform (e.g. Windows native), or checker area |
| **`[PROPOSAL]`** | Future design direction or independent compiler research idea |

## 3. Compiler Research Output Template

1. **Scope & Compiler Version**: exact commit/release inspected.
2. **Primary Sources Cited**: exact URLs or local paths checked.
3. **Findings by Status**: `[IMPLEMENTED]` vs `[DOCUMENTED]` vs `[EXPERIMENTAL]` vs `[PROPOSAL]`.
4. **Minimal Reproduction / Verification Command**: exact commands so readers can reproduce.
5. **Open Questions & Limitations**: what could not be verified locally (e.g., missing `blood`/LLVM toolchain).
