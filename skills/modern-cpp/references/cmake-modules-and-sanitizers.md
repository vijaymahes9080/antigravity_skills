# CMake `import std;`, C++23 Modules & Sanitizer Presets

## 1. CMake 3.30+ Modules & Standard Library (`import std;`)

```cmake
cmake_minimum_required(VERSION 3.30)
project(EngineCore LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)
set(CMAKE_CXX_SCAN_FOR_MODULES ON)
set(CMAKE_CXX_MODULE_STD ON)

add_library(engine_core)
target_sources(engine_core
  PUBLIC
    FILE_SET cxx_modules TYPE CXX_MODULES FILES
      src/ring_buffer.cppm
  PRIVATE
    src/ring_buffer.cpp
)
target_compile_features(engine_core PUBLIC cxx_std_23)
```

### Critical Module Build Trap: BMI Cache Invalidation
When building with `import std;` alongside `-fsanitize=address` or `-fsanitize=thread`, the compiled Binary Module Interface (`.pcm`/`.ifc`) must match the exact instrumentation and ABI flags of every consumer target. **Never reuse a build directory across sanitizer toggles**—always separate out-of-tree build directories (`build/debug-asan`, `build/debug-tsan`, `build/release`) via `CMakePresets.json`.

## 2. `CMakePresets.json` for Continuous ASan + UBSan + TSan

Pair every CI pipeline with isolated sanitizer presets (note: **ASan and TSan are mutually exclusive** and cannot link into the same binary):

```json
{
  "version": 6,
  "configurePresets": [
    {
      "name": "asan-ubsan",
      "generator": "Ninja",
      "binaryDir": "${sourceDir}/build/asan-ubsan",
      "cacheVariables": {
        "CMAKE_BUILD_TYPE": "RelWithDebInfo",
        "CMAKE_CXX_FLAGS": "-Wall -Wextra -Wpedantic -Werror -fsanitize=address,undefined -fno-omit-frame-pointer -fno-sanitize-recover=all"
      }
    },
    {
      "name": "tsan",
      "generator": "Ninja",
      "binaryDir": "${sourceDir}/build/tsan",
      "cacheVariables": {
        "CMAKE_BUILD_TYPE": "RelWithDebInfo",
        "CMAKE_CXX_FLAGS": "-Wall -Wextra -Wpedantic -Werror -fsanitize=thread -fno-omit-frame-pointer"
      }
    }
  ]
}
```
- **`-fno-sanitize-recover=all`**: Forces UBSan to abort immediately on first undefined behavior (signed overflow, misaligned read, null deref) instead of printing warnings and continuing into corrupted state.
- **ASan Runtime Environment**: Run `ASAN_OPTIONS=detect_leaks=1:strict_string_checks=1:detect_stack_use_after_return=1 ctest --test-dir build/asan-ubsan --output-on-failure`.
