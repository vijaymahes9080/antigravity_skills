---
name: modern-cpp
description: Idiomatic modern C++20 and C++23 engineering, RAII memory safety, smart pointers, ranges, concepts, CMake builds, and valgrind/ASan memory leak prevention.
---

# Master Modern C++ (C++20/C++23) Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Systems Programming & High-Performance Software Engineering
- **Target Roles**: C++ Systems Engineer, Embedded/HPC Developer, Game/Engine Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "modern c++", "cpp20", "cpp23", "smart pointers", "raii", "cmake build", "memory leak fix cpp", "concepts and ranges".
- **Contextual Inferences**: Repositories containing `CMakeLists.txt`, `.cpp`, `.hpp`, `.h` files.
- **Chained Predecessors**: `task-decomposition`, `root-cause-debugging`.
- **Explicit Exclusions**:
  - Do NOT use for pure C99/C11 codebases without C++ support, or managed languages (Python, Java, TypeScript).

## 3. Real-Time Execution & Research Workflow

### Step 1: Live Toolchain, Compiler & Standard Inspection
- Verify CMake, compiler version, and C++ standard non-destructively:
  ```bash
  cmake --version; g++ --version 2>/dev/null || clang++ --version 2>/dev/null
  grep -i "CMAKE_CXX_STANDARD" CMakeLists.txt
  ```
- Use `search_web` to verify C++20/C++23 standard library support (`std::format`, `std::expected`, `std::ranges`) for the exact compiler version in use.

### Step 2: RAII, Concepts & Zero-Overhead Abstractions
- Eliminate raw owning pointers (`new`/`delete`); use `std::unique_ptr` for exclusive ownership and `std::shared_ptr`/`std::weak_ptr` for shared lifetimes.
- Use C++20 `concept`s, `std::ranges`, `std::span`, and `std::string_view` for zero-allocation interfaces:
  ```cpp
  #include <concepts>
  #include <string_view>

  template<typename T>
  concept Numeric = std::integral<T> || std::floating_point<T>;

  class ResourceHandler {
  public:
      explicit ResourceHandler(std::string_view name) : resourceName_(name) {}
      [[nodiscard]] std::string_view getName() const noexcept { return resourceName_; }
  private:
      std::string resourceName_;
  };
  ```

### Step 3: Sanitizer-Enabled Build & Test
- Compile with `-Wall -Wextra -Wpedantic -fsanitize=address,undefined` and run `ctest`:
  ```bash
  cmake -B build -S . -DCMAKE_BUILD_TYPE=Debug -DENABLE_ASAN=ON
  cmake --build build --parallel
  ctest --test-dir build --output-on-failure
  ```

## 4. Efficiency, Effectiveness & Creativity
- **Rule of Zero**: Design classes that rely on RAII members (`std::vector`, `std::unique_ptr`) so custom destructors/copy/move operators are unnecessary.
- **Compile-Time Evaluation**: Push invariants to compile time with `constexpr`, `consteval`, and `static_assert`.

## 5. Verification Gates & Quality Standards
- **Warning-Free Build Gate**: Zero compiler warnings under `-Wall -Wextra -Wpedantic`.
- **Sanitizer Gate**: AddressSanitizer (ASan) and UndefinedBehaviorSanitizer (UBSan) report zero leaks, use-after-free, or UB.
- **Test Gate**: `ctest --test-dir build --output-on-failure` passes 100%.

## 6. Anti-Patterns & Edge Cases
- **Dangling `std::string_view` / `std::span`**: Returning a `string_view` to a temporary `std::string` that is destroyed at the semicolon.
- **Double-Free**: Wrapping the same raw pointer in two separate `std::unique_ptr`s.
- **Unsafe C Functions**: Never use `strcpy`, `sprintf`, or `gets`; use `std::format`, `std::string`, or bounded containers.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Lifetime & Ownership First**: Make ownership unmistakable with RAII, smart pointers, `std::span`/`std::string_view`, concepts, and zero raw `new`/`delete` in application code.
- **Continuous Safety Nets**: Compile with `-Wall -Wextra -Wpedantic -Werror` and run ASan, UBSan, and TSan in CI—memory corruption bugs are cheaper to catch in 2 seconds than 2 weeks.
- **Measure Hardware Reality**: Cache locality, contiguous layouts (`std::vector`), and avoiding hidden copies routinely beat micro-benchmarking clever abstractions.
