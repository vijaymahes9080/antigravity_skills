# Systems Development & Supported Use-Case Reference

## 1. Supported Experimental Workflows

Before starting any build, verify in the installed `blood guide std` and
`examples/` that every required API exists and passes tests on the target OS:

| Use Case | Readiness Guidance | Verification Requirement |
| :--- | :--- | :--- |
| **CLI tools** | Good fit for experiments | Test arg parsing, exit codes, stdout/stderr, and cross-platform paths |
| **Native standalone utilities** | Good fit | Test `blood build` and verify linked system libs |
| **File-processing tools** | Good fit (check stdlib fs effects) | Declare filesystem effects explicitly; test with synthetic temp files |
| **Networking / HTTP experiments** | Experimental | Use **synthetic test data only**; do not expose directly to untrusted internet traffic |
| **WebAssembly apps** | Supported targets (`wasm32-wasip1`, `wasm32-unknown-unknown`) | Confirm flags via `blood build --help` and test in actual Wasm runtime |
| **Systems prototypes** | Good fit | Document ownership/checker limitations and test edge cases |
| **Compiler research** | Strong fit | Separate compiler facts from independent proposals |
| **Low-resource / hardware-aware** | Experimental | Measure actual RSS, binary size, and CPU time on target hardware |

## 2. Dependency Evaluation Gate

Before adding any third-party Blood package:
1. Confirm it builds and passes tests with your **exact pinned Blood release**.
2. Check maintenance activity, open bugs, and documented limitations.
3. Verify it does not rely on unaudited cryptography, TLS, or unsafe FFI.
4. Prefer standard library modules (`blood map --sig 'std.*'`) when sufficient.

## 3. When to Recommend an Alternative

If a task requires **production TLS/crypto, mature ecosystem drivers, guaranteed
LTS ABI stability, or certified memory-safety compliance**, state Blood's
pre-alpha limitation plainly and recommend a verified alternative:
- **Production systems/CLIs/embedded/WASM**: **Rust** (`rust-programming-pro-max`)
- **Enterprise backends/JVM/ecosystem**: **Java** (`java-programming-pro-max`)
- **Hybrid prototype**: keep security/TLS/persistence behind a hardened Rust/Java boundary while experimenting with Blood in an isolated component.
