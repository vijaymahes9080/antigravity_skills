# Blood Programming Pro Max

An independent, primary-source, version-aware AI programming skill for the **Blood** programming language developed by **Anomaly** ([blood-lang.org](https://blood-lang.org/), [anomalyco/blood](https://github.com/anomalyco/blood)).

> **Important:** Blood is an evolving **pre-alpha** language. This skill intentionally avoids duplicating volatile upstream syntax and instead enforces a strict discovery-first workflow anchored on the installed compiler (`blood --version`, `blood guide`, `blood map --sig`), `skills/blood/SKILL.md`, and passing official examples.

## Structure

```text
blood-programming-pro-max/
├── SKILL.md                              # Core rules, sources, 10 modes, 10-step loop
├── agents/
│   └── openai.yaml                       # Agent metadata & invocation policy
├── references/
│   ├── language-reference.md             # Discovery-first syntax & stdlib workflow
│   ├── ownership-effects.md              # Ownership without lifetimes, views, needs/provides, fails
│   ├── compiler-toolchain.md             # CLI, Windows 11/LLVM/WSL, pipeline, WASM
│   ├── systems-development.md            # Supported app workflows & dependency gating
│   ├── hardware-optimization.md          # Layout, LLVM opts, SIMD, fair comparisons
│   ├── testing-compatibility.md          # Property tests, verify, pinning, pre-alpha safety
│   └── research-workflows.md             # PL/compiler research & claim-status taxonomy
└── scripts/
    ├── inspect_blood_project.py          # Zero-dependency Blood/LLVM/WSL inspector
    └── validate_skill.py                 # Skill structure, frontmatter & link validator
```

## Operating Modes

`LEARN` · `BUILD` · `RESEARCH` · `COMPILER` · `DEBUG` · `OPTIMIZE` · `COMPARE` · `REVIEW` · `TEST` · `MIGRATE`

## Validation

```bash
python scripts/validate_skill.py .
python scripts/inspect_blood_project.py /path/to/blood-project
```

## Primary Sources

- https://github.com/anomalyco/blood
- https://blood-lang.org/
- https://github.com/anomalyco/blood/releases
- https://github.com/anomalyco/blood/tree/dev/docs
- https://github.com/anomalyco/blood/tree/dev/examples
- https://github.com/anomalyco/blood/tree/dev/skills/blood
