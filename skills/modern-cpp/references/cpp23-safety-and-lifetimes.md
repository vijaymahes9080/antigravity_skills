# C++23 Safety: `std::expected`, View Lifetimes & Cache Locality

## 1. Error Handling Without Exceptions: `std::expected<T, E>`

In latency-sensitive, embedded, or ABI-boundary C++23 code, prefer `std::expected<T, Error>` with monadic combinators (`.and_then`, `.transform`, `.or_else`) over `errno`, out-parameters, or sentinel magic numbers:

```cpp
#include <expected>
#include <string>
#include <string_view>

enum class ParseError { EmptyInput, OutOfRange };

[[nodiscard]] std::expected<int, ParseError> parse_port(std::string_view raw) noexcept {
    if (raw.empty()) return std::unexpected(ParseError::EmptyInput);
    int val = 0;
    for (char c : raw) {
        if (c < '0' || c > '9') return std::unexpected(ParseError::OutOfRange);
        val = val * 10 + (c - '0');
        if (val > 65535) return std::unexpected(ParseError::OutOfRange);
    }
    return val;
}
```

## 2. View Lifetime Dominance Rules (`std::string_view`, `std::span`)

1. **Parameters Only, Rarely Return Types**: Passing `std::string_view` or `std::span<const T>` downward into functions is zero-copy and safe because callers keep arguments alive until the call returns. Returning a view from a method is only valid if the pointed-to buffer belongs to `*this` (and document that invalidation matches container mutation).
2. **Dangling Temporary Trap**: Never initialize `std::string_view sv = build_temp_string();`—the temporary `std::string` dies at the semicolon, leaving `sv` dangling.
3. **Range-Based `for` Lifetime Fix in C++23**: C++23 fixed lifetime extension for temporaries in range-based `for` initializers, yet dangling views returned inside chained helper calls still trigger use-after-free—verify under ASan + `-Wdangling` (Clang 16+).

## 3. Ownership, Rule of Zero & Data-Oriented Layout

- **Rule of Zero**: Compose classes out of RAII members (`std::vector`, `std::unique_ptr`, `std::jthread`) so compiler-generated move/destroy operations remain optimal and leak-free.
- **C++20 `std::jthread` + `std::stop_token`**: Replace raw `std::thread` to guarantee automatic join-on-destruction and cooperative cancellation.
- **C++23 `std::mdspan` & Contiguous Memory**: Replace pointer-chasing trees or `std::vector<std::shared_ptr<Node>>` on hot loops with flat `std::vector` arenas + integer indices or `std::mdspan` over contiguous slabs to eliminate cache misses and ref-count atomic contention.
- **C++26 Horizon**: Prepare interfaces for contracts (`pre`/`post` invariants) and static reflection (P2996) by keeping invariants explicit and avoiding preprocessor macro magic.
