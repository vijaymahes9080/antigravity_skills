# Ownership, Views, Typed Effects & Concurrency Reference

## 1. Ownership Without Lifetimes

- **Design goal (documented in `anomalyco/blood`)**: compile-time memory safety
  with **no garbage collector** and **no explicit lifetime annotation syntax (`'a`)**.
- **Structural scope & view tracking**: Blood tracks ownership, moves, mutable
  access, and views (`view T` / `buf<T>`) structurally. Illegal escapes
  (such as returning or storing a view past its backing scope, e.g.
  `view_escapes`) and value leaks are diagnosed at compile time.
- **Debugging ownership errors**:
  1. Read the **full compiler diagnostic** (do not patch blindly).
  2. Identify which binding owns the backing storage and where the view/borrow
     tries to outlive it.
  3. Prefer restructuring data flow (returning an owned value or keeping the
     consumer inside the owner's scope) rather than suppressing checks.
  4. Check documented ownership-checker gaps for your exact compiler version —
     compiling cleanly is **not** a formal proof of absence of every bug class.

## 2. Typed Effects & Services (`needs` / `provides`)

- Blood's effect/service system lets functions declare external capabilities
  (such as filesystem access or clocks) in their signature via constructs like
  `needs { ... }`, while callers or tests supply implementations (`provides`).
- **Compile-time resolution**: service routing is resolved at compile time,
  making side effects explicit and enabling deterministic unit/integration tests
  by swapping real IO/time for synthetic fakes.
- **Verify exact syntax**: run `blood guide language` and inspect `examples/`
  because effect/service syntax can evolve between pre-alpha releases.

## 3. Error Handling (`fails { ... }`)

- Functions can declare typed failure modes (such as `fails { ... }`) so
  callers handle expected error paths explicitly.
- Never assume exception throwing (`try`/`catch`) or Rust `?` syntax without
  checking your installed compiler's guide.

## 4. Refinement Types & Compiler-Enforced Verification

- Blood explores compiler-enforced constraints and includes a `verify` library
  for bounded **model checking** over reachable states of finite models.
- Always distinguish:
  - **Implemented & runnable** in your installed `blood` binary
  - **Experimental / bounded** (e.g., finite state space checked by `verify`)
  - **Planned / research proposal**

## 5. Structured Concurrency & Memory Representation

- Check `blood guide` and `blood map --sig` for the exact concurrency APIs
  available in the installed compiler before writing concurrent tasks.
- Always verify cancellation behavior, shared-state rules, and stack/heap
  allocation behavior empirically against real compiler output.
