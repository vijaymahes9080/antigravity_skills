# Ownership, Memory Layout, Concurrency & Unsafe Reference

Covers ownership/borrowing/lifetimes, stack/heap layout, smart pointers,
`Send`/`Sync`, atomics, multithreading, and explicit `unsafe` invariants.

## 1. Ownership & Borrowing Mental Model

- **Three core rules**:
  1. Every value has exactly one owner.
  2. At any point, you may have **either** any number of shared references (`&T`) **or** exactly one exclusive mutable reference (`&mut T`).
  3. Values are dropped deterministically when their owner leaves scope (RAII).
- **Fixing common borrow-checker errors cleanly (do NOT fight with `Rc<RefCell<...>>` first)**:
  - *Split borrows*: borrow disjoint struct fields separately (`&mut s.a`, `&s.b`) instead of calling a method that borrows all of `&mut self`.
  - *Clone only small/cold data*: `.clone()` is fine for `Arc`, `Bytes`, or cold error paths; avoid cloning large `Vec`/`String` inside hot loops.
  - *Index / arena handles*: for graphs, trees, or doubly linked structures, store nodes in a `Vec<Node>` and pass lightweight typed indices (`struct NodeId(usize)`) or use a slotmap/arena.
  - *Owned vs borrowed APIs*: accept `&str` over `&String`, `&[T]` over `&Vec<T>`, `Cow<'_, str>` when allocation is conditional.

## 2. Lifetimes & Variance

- Lifetimes describe **how long references remain valid** — they never extend a value's lifetime.
- Follow elision rules; name lifetimes only when the compiler needs to relate inputs to outputs (`fn first_word<'a>(s: &'a str) -> &'a str`).
- **Edition 2024 `use<...>`**: explicitly control which generic/lifetime parameters an `-> impl Trait` return type captures.
- **Avoid self-referential structs**: prefer indices, `Cow`, or `Pin` (primarily inside async state machines) instead of storing a reference to a sibling field.

## 3. Stack, Heap & Memory Layout

- **Stack**: fixed-size, LIFO, ultra-fast, limited size (typically 1–8 MB on OS threads; much smaller on embedded MCUs — avoid huge `[u8; 65536]` locals on small stacks!).
- **Heap**: dynamically sized (`Box<T>`, `Vec<T>`, `String`, `HashMap`). Prefer contiguous buffers (`Vec<T>`) over pointer-chasing (`Vec<Box<T>>` or `LinkedList`).
- **Layout inspection**:
  - `std::mem::size_of::<T>()` and `align_of::<T>()`
  - `#[repr(C)]` for FFI structs; `#[repr(transparent)]` for zero-overhead newtypes; `#[repr(u8)]` / explicit tags for wire/enum layouts.
  - Order struct fields from **largest to smallest alignment** when `#[repr(C)]` (Rust's default `repr(Rust)` automatically reorders fields to minimize padding).
  - Watch **enum size skew**: if one enum variant is 512 bytes and 10 variants are 8 bytes, every value takes 512+ bytes — `Box` the rare huge variant!

## 4. Smart Pointers

| Type | Ownership | Thread-Safe | Use When |
| :--- | :--- | :--- | :--- |
| `Box<T>` | Single (heap) | If `T: Send/Sync` | Recursive types, large values, `dyn Trait` |
| `Rc<T>` | Shared (single-thread) | **No** | Graphs/DAGs on one thread |
| `Arc<T>` | Shared (atomic refcount) | **Yes** | Shared immutable/locked state across threads |
| `RefCell<T>` | Interior mutability (runtime borrow check) | **No** | Single-threaded mutation behind `&self` (panics on conflicting borrow) |
| `Mutex<T>` / `RwLock<T>` | Interior mutability (blocking lock) | **Yes** | Shared mutable state across threads |
| `Cow<'a, B>` | Borrowed or owned | If `B` is | Avoid allocating when input usually needs no mutation |
| `OnceLock<T>` | Write-once lazy init | **Yes** | Thread-safe globals/caches (replaces `lazy_static`/`once_cell` in std) |

## 5. `Send`, `Sync`, Threads & Synchronization

- **`Send`**: safe to transfer ownership to another thread.
- **`Sync`**: safe to share `&T` across threads (`T: Sync` ⇔ `&T: Send`).
- **Prefer message passing or scoped threads** (`std::thread::scope`) for borrowing local stack data cleanly without `'static` + `Arc`.
- **Deadlock prevention**: always acquire multiple locks in a **strict global order**, keep critical sections tiny, never invoke arbitrary user callbacks while holding a lock, and prefer `parking_lot::Mutex` or std `Mutex` appropriately.
- **CPU parallelism**: use **`rayon`** (`par_iter()`) for data-parallel CPU workloads instead of spawning raw OS threads or overloading Tokio's async workers.

## 6. Atomics & Memory Ordering

| Ordering | Guarantee | Use When |
| :--- | :--- | :--- |
| `Relaxed` | Atomicity only, no cross-thread ordering | Simple counters/metrics with no dependent data |
| `Acquire` / `Release` | Synchronizes-with pair publishing prior writes | Flags, SPSC queues, custom locks |
| `AcqRel` | Combined `Acquire` + `Release` for RMW ops | Reference counts, CAS loops |
| `SeqCst` | Total global order across all threads | Default when unsure; multi-variable invariants |

Never invent lock-free algorithms in production unless justified, formally reasoned, and stress-tested with **Loom** / **Miri** / **TSan**.

## 7. Unsafe Rust & Safety Invariants

`unsafe` does **not** turn off the borrow checker — it only unlocks five superpowers: dereferencing raw pointers, calling `unsafe fn`/FFI, accessing `static mut` (prefer `Atomic*`/`OnceLock`!), implementing `unsafe trait`, and accessing `union` fields.

### Mandatory Safety Rules

1. Keep `unsafe` blocks as **small as possible**, wrapped behind a **sound safe abstraction** (minimal unsafe surface area).
2. Always write a `// SAFETY: ...` comment immediately above every `unsafe` block citing the exact precondition that holds.
3. Always write a `# Safety` section in rustdoc on every `unsafe fn` and `unsafe trait`.
4. **Never trigger Undefined Behavior (UB)**: no dangling pointers, no unaligned reads/writes, no aliasing `&mut T` violations (Stacked/Tree Borrows), no reading uninitialized memory (`MaybeUninit<T>`), no invalid enum discriminants or `bool` bytes.
5. Verify supported `unsafe` code under **`cargo +nightly miri test`**.
