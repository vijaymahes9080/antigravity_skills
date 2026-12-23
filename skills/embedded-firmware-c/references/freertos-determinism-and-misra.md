# FreeRTOS Determinism, HardFault Triage & MISRA C:2023/2025

## 1. The NVIC Priority Inversion Trap (`configMAX_SYSCALL_INTERRUPT_PRIORITY`)

On ARM Cortex-M, **numerically lower NVIC priority = higher hardware urgency** (`0` is highest). Two fatal FreeRTOS mistakes occur here:
1. **Calling `xQueueSendFromISR()` from an ISR with priority numerically `< configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY`**: Those high-priority interrupts bypass `BASEPRI` masking and corrupt FreeRTOS kernel linked lists unpredictably under load. Keep `configASSERT(ucCurrentPriority >= ucMaxSysCallPriority)` active in debug builds!
2. **Using a Binary Semaphore for Mutual Exclusion**: Binary semaphores lack **Priority Inheritance**, allowing a medium-priority task to starve a low-priority lock-holder and deadlock a high-priority control loop. Always use `xSemaphoreCreateMutex()` (or `xSemaphoreCreateMutexStatic()`) for shared resources, and never take a mutex inside an ISR.

## 2. Zero-Heap Determinism & Stack Guardrails

- Disable dynamic allocation after boot (`configSUPPORT_DYNAMIC_ALLOCATION = 0` or `heap_4` used strictly during init before `vTaskStartScheduler()`).
- Prefer `xTaskCreateStatic()`, `xQueueCreateStatic()`, and fixed-size ring buffers.
- Enable `configCHECK_FOR_STACK_OVERFLOW = 2` (canary pattern check) plus Cortex-M33 `PSPLIM` hardware stack limit registers where available, and verify peak stack watermarks with `uxTaskGetStackHighWaterMark()` during soak tests.

## 3. HardFault `CFSR` Register Triage

When a board hits `HardFault_Handler`, read `SCB->CFSR` (Configurable Fault Status Register), `SCB->HFSR`, `SCB->MMFAR`, and `SCB->BFAR` from the stacked frame (`MSP` vs `PSP` checked via bit 2 of `EXC_RETURN` in `LR`):
- **`UFSR.UNALIGNED` / `DIVBYZERO`**: Unaligned multi-word access (`LDM`/`STM`) or divide by zero.
- **`BFSR.PRECISERR` + `BFSR.BFARVALID`**: Read `SCB->BFAR` for the exact faulting peripheral or out-of-bounds pointer address (often an unclocked RCC peripheral!).
- **`MMFSR.DACCVIOL`**: MPU violation—usually stack overflow into the guard region or null-pointer dereference trapped at `0x00000000`.

## 4. MISRA C:2023 / 2025 & Host-Testable HAL

- Enforce fixed-width types (`<stdint.h>`, `<stdbool.h>`), `const`-correct pointers, `U`/`UL` suffixes on bitwise masks (`1UL << 7`), and checked return values on every FreeRTOS/HAL call.
- Isolate register accesses (`*(volatile uint32_t *)`) inside thin `hal_*.c` drivers so state machines, CRC/protocol parsers, and PID loops compile natively on host CI (`gcc -Wall -Wextra -Werror -fsanitize=address,undefined`) under Unity/CppUTest.
- Require signed firmware images (ECDSA P-256 / Ed25519 in MCUboot) with dual-bank A/B swap + watchdog-confirmed boot rollback before disabling SWD debug ports in production option bytes.
