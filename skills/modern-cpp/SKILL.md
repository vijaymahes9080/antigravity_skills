---
name: modern-cpp
description: Engineer safe, high-performance C++20/C++23/C++26 systems with RAII ownership, std::expected, CMake 3.30+ modules (import std), Address/Undefined/Thread Sanitizers, and cache-aware layouts.
---

# Modern C++ (C++20/23/26) Systems & Lifetime Engineering

Undefined behavior in C++ does not crash politely at the offending line—it hands the optimizer permission to delete your bounds check three functions downstream, or turns a dangling `std::string_view` into silent heap corruption that only surfaces in release builds on customer hardware.

## 1. Boundary Scope & Activation
- **Activate For**: C++20/C++23/C++26 engines, libraries, `CMakeLists.txt` / `CMakePresets.json` builds, `import std;` modules, RAII/smart-pointer refactors, `std::expected` error paths, and ASan/UBSan/TSan integration.
- **Skip / Hand Off**: Bare-metal C99/C11 microcontroller firmware (`embedded-firmware-c`) or managed JVM/Python/TypeScript runtimes.

## 2. Veteran Mental Model: Make Invalid Lifetimes Unrepresentable

Encode ownership directly into types so human memory is never the safety mechanism:
- **Exclusive ownership**: `std::unique_ptr<T>` (zero overhead, explicit transfer via `std::move`).
- **Non-owning downward views**: `std::span<const T>` and `std::string_view`—safe when passed down into callees, lethal when returned from temporaries or stored past source container mutation.
- **Rule of Zero**: Build domain structs exclusively out of RAII members (`std::vector`, `std::jthread`, `std::unique_ptr`) so custom destructors and copy/move bugs vanish.

## 3. Production War Stories & Failure Modes
1. **The Dangling `std::string_view` Temporary**: Writing `std::string_view key = make_key();` destroys the returned `std::string` at the semicolon; unit tests without ASan read stale stack bytes that happen to look intact until optimization level `-O2` reuses the slot.
2. **Poisoned Module BMI Cache Across Sanitizer Flags**: Under C++23 `import std;`, toggling `-fsanitize=address` inside an existing CMake build directory reuses uninstrumented `.pcm`/`.ifc` module artifacts, causing bizarre linker errors or missed checks. Isolate every build flavor in its own `CMakePresets.json` binary directory.
3. **Signed Overflow Optimization Trap**: Relying on signed integer wraparound (`int x = INT_MAX; x + 1`) is UB—GCC/Clang `-O2` assumes overflow never happens and strips defensive `if (x + n < x)` security checks. Always run `-fsanitize=undefined -fno-sanitize-recover=all`.
4. **`std::shared_ptr` Atomic Contention & Cycles**: Sprinkling `shared_ptr` inside inner loops bounces cache lines across CPU cores on every copy/destroy; pass `const T&` or `std::span` to observers and store flat contiguous `std::vector` arenas where possible.

## 4. 2026–2040 C++ Standards & Idioms
- **C++23 Error Flows (`std::expected`)**: Replace `errno`, sentinel `-1` returns, and exception-heavy hot paths with `std::expected<T, E>` + `.and_then()` / `.transform()`.
- **CMake 3.30+ Modules**: Adopt `CMAKE_CXX_SCAN_FOR_MODULES ON`, `FILE_SET cxx_modules TYPE CXX_MODULES`, and `import std;` where toolchain support (Clang 18+/GCC 14+/MSVC) is verified.
- **Cooperative Concurrency**: Use `std::jthread` + `std::stop_token` instead of bare `std::thread`, and verify lock-free or multi-threaded code under ThreadSanitizer (`TSan`).

```cpp
#include <expected>
#include <span>
#include <string_view>

enum class DecodeError { TooShort, BadHeader };

[[nodiscard]] std::expected<std::span<const std::byte>, DecodeError>
extract_payload(std::span<const std::byte> frame, std::string_view expected_magic) noexcept {
    if (frame.size() < expected_magic.size()) {
        return std::unexpected(DecodeError::TooShort);
    }
    for (std::size_t i = 0; i < expected_magic.size(); ++i) {
        if (std::to_integer<char>(frame[i]) != expected_magic[i]) {
            return std::unexpected(DecodeError::BadHeader);
        }
    }
    return frame.subspan(expected_magic.size());
}
```

## 5. Deep Reference Guides
- CMake 3.30+ `import std;`, `FILE_SET CXX_MODULES`, BMI cache isolation, and `CMakePresets.json` sanitizer configs: [references/cmake-modules-and-sanitizers.md](references/cmake-modules-and-sanitizers.md)
- `std::expected` monadic errors, view lifetime dominance rules, `std::mdspan`, and UB defense: [references/cpp23-safety-and-lifetimes.md](references/cpp23-safety-and-lifetimes.md)

## 6. Verification Gates & Commands
```bash
cmake --preset asan-ubsan
cmake --build build/asan-ubsan --parallel
ASAN_OPTIONS=detect_leaks=1:strict_string_checks=1 ctest --test-dir build/asan-ubsan --output-on-failure
```
- **Pass Criteria**: Zero compiler warnings under `-Wall -Wextra -Wpedantic -Werror`, zero ASan/UBSan findings (`-fno-sanitize-recover=all`), separate TSan preset clean on concurrent code, and 100% passing `ctest`.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Confirm C++ standard floor (`20` vs `23`), exception policy (`-fno-exceptions` + `std::expected` vs exceptions), compiler/CMake minimum versions, and ABI stability constraints before designing headers or modules.
- **Post-Incident `/learn`**: Log discovered UB patterns, sanitizer suppression pitfalls, or CMake module cache traps into `learning_proposal.md`.
- **Deep `/boost`**: Escalate to `/boost` for TSan data-race root-causing, lock-free ABA bugs, or template constraint/concept diagnostics across deep generic code.
- **Cross-Domain `/automatic-choose-skills`**: Hand off deterministic C microcontroller work to `embedded-firmware-c`, container multi-stage builds to `docker-containerization`, and deep RCA to `root-cause-debugging`.
