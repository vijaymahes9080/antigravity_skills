# Embedded `no_std`, Bare-Metal & FFI Reference

Covers `no_std` embedded systems (Cortex-M, RISC-V, ESP32, RP2040/RP2350),
Embassy async embedded, target hardware checks, Foreign Function Interface (FFI),
C ABI compatibility, and cross-language ownership invariants.

## 1. Pre-Code Hardware & Target Checklist (Mandatory for Embedded)

Never write bare-metal code before verifying:

1. **Target triple & core**: e.g., `thumbv7em-none-eabihf` (Cortex-M4F/M7F), `thumbv6m-none-eabi` (Cortex-M0+), `thumbv8m.main-none-eabihf` (Cortex-M33 / RP2350), `riscv32imac-unknown-none-elf`.
2. **Memory map (`memory.x`)**: exact `FLASH` origin/size and `RAM` origin/size (never overflow stack or heap!).
3. **Peripheral interfaces**: pinout, clock tree, voltage levels, DMA channels, pull-ups, and interrupt priorities.
4. **Flashing / debugging probe**: `probe-rs` (`cargo embed` / `probe-rs run`), OpenOCD, `defmt` RTT logging.
5. **Runtime model**: blocking `cortex-m-rt` / `embedded-hal` **vs** async **`embassy-rs`**.

---

## 2. `no_std` Fundamentals

- Opt out of `std` with `#![no_std]` (and `#![no_main]` for bare-metal firmware).
- Core primitives live in `core::*`. Only opt into `alloc` if a deterministic global allocator is truly required and bounded.
- **Panic strategy**: embedded targets **must** define a `#[panic_handler]` (e.g., `panic-probe`, `panic-halt`, or `panic-reset` with hardware watchdog).
- **Avoid heap fragmentation**: prefer fixed-capacity containers from **`heapless`** (`heapless::Vec`, `heapless::String`, `heapless::spsc::Queue`) over dynamic `std`/`alloc` collections.
- **Critical sections & interrupts**: share peripherals/state safely across ISRs using `critical_section::Mutex<RefCell<Option<T>>>` or `embassy-sync` primitives — keep critical sections microsecond-short!
- **DMA safety**: buffers passed to DMA must remain live, properly aligned, and unaliased for the entire transfer (use `'static` or `embassy`'s async DMA guards; handle D-Cache invalidation/flushing on Cortex-M7/cached MCUs!).

## 3. Embassy Async Embedded Stack (Verified 2027-01)

- Key crates: `embassy-executor` **0.9.x**, `embassy-time` **0.5.x**, `embassy-sync` **0.7.x**, `embassy-net` **0.9.x**, HALs (`embassy-rp`, `embassy-stm32`, `embassy-nrf`) **0.8.x**.
- Eliminates manual interrupt state machines for timers, UART/SPI/I2C, BLE, and TCP/UDP while running zero-heap, single-stack cooperative tasks on microcontrollers.
- Always configure watchdog timers (`Watchdog`) on production IoT/robotics firmware so a wedged peripheral cannot leave hardware in an unsafe state.

---

## 4. Foreign Function Interface (FFI) & C ABI Safety

### Edition 2024 FFI Syntax

- Use **`unsafe extern "C" { ... }`** (required in Edition 2024).
- Mark exported symbols with **`#[unsafe(no_mangle)]`** (required in Edition 2024).

```rust
#[repr(C)]
pub struct PacketHeader {
    pub version: u8,
    pub flags: u8,
    pub length: u16,
}

#[unsafe(no_mangle)]
pub extern "C" fn process_header(ptr: *const PacketHeader) -> i32 {
    if ptr.is_null() {
        return -1;
    }
    // SAFETY: Caller guarantees `ptr` is non-null, properly aligned, points to
    // a valid initialized `PacketHeader`, and is not mutated concurrently.
    let header = unsafe { &*ptr };
    i32::from(header.length)
}
```

### FFI Invariants Checklist

1. **Null checks & alignment**: always check incoming raw pointers for null (and verify alignment/slice lengths before `slice::from_raw_parts`).
2. **Never unwind across FFI**: panicking across an `extern "C"` boundary is **Undefined Behavior**. Wrap fallible Rust logic in `std::panic::catch_unwind` and return an integer error code (or use `extern "C-unwind"` only when both sides explicitly support it).
3. **Matching allocators / ownership**: **never** `Box::from_raw` memory allocated by C's `malloc`, and never let C `free()` memory allocated by Rust's allocator. Expose paired `foo_new()` / `foo_free()` functions in the library owning the allocation.
4. **Strings**: use `CStr` (borrowed) and `CString` (owned, NUL-terminated). Reject interior NUL bytes explicitly.
5. **Opaque handles**: expose `*mut MyType` (opaque C struct forward declaration) rather than leaking unstable `repr(Rust)` internals.
6. **Bindgen / cbindgen**: generate bindings automatically (`bindgen` for C -> Rust, `cbindgen` for Rust -> C header) and validate struct layout sizes/offsets in tests (`size_of`, `offset_of`).
