---
name: embedded-firmware-c
description: Deterministic Embedded C firmware for ARM Cortex-M7/M33/M4 microcontrollers, FreeRTOS real-time scheduling, DMA D-Cache coherency, MPU protection, MISRA C:2023/2025 safety, and host-testable HAL design.
---

# Bare-Metal Embedded C & Real-Time Cortex-M Firmware

On a desktop, a race condition throws an exception or logs a stack trace. On an ARM Cortex-M7 motor controller or medical sensor, forgetting that DMA bypasses the CPU D-Cache or placing one `xQueueSendFromISR()` inside an interrupt with NVIC priority `0` causes silent corruption that disappears the moment you attach a debugger.

## 1. Boundary Scope & Activation
- **Activate For**: Bare-metal and RTOS C firmware (ARM Cortex-M0+/M4/M7/M33, STM32, nRF52/53, ESP32), FreeRTOS task/ISR design, DMA + MPU + cache coherency, linker scripts (`.ld`), MISRA C static analysis, and SWO/RTT telemetry.
- **Skip / Hand Off**: Desktop/server C++20/23 (`modern-cpp`), Linux user-space applications, or TinyML model quantization (`edge-ai-tinyml`—collaborate at the inference buffer boundary).

## 2. Veteran Mental Model: Bus-Matrix Truth Over CPU Illusion

What the CPU core sees inside registers and L1 D-Cache is **not** always what lives in physical SRAM on the AHB/AXI bus matrix. Every hardware-software seam—ISRs, DMA descriptors, dual-core mailboxes, Flash banks—requires an explicit **memory-ordering, cache-coherency, and bounded-WCET (Worst-Case Execution Time) contract**:
- Never allocate heap dynamically (`malloc`/`free`) after `vTaskStartScheduler()`.
- Never spin indefinitely on a peripheral status bit without a hardware-timed cycle/tick escape.
- Keep ISRs microsecond-short: clear the hardware flag, push/notify via `FromISR`, and exit.

## 3. Production War Stories & Failure Modes
1. **The Phantom Cortex-M7 DMA Corruption**: A 250-byte SPI RX buffer sat adjacent to a `bool packet_ready` flag on the same 32-byte D-Cache line. Calling `SCB_InvalidateDCache_by_Addr()` discarded the flag write back to SRAM, turning a 99.9% reliable link into an unreproducible field freeze. Align and pad every cacheable DMA buffer to 32-byte multiples—or isolate DMA rings in an MPU Non-Cacheable SRAM section.
2. **Inverted NVIC Priority Corrupting FreeRTOS Kernel Lists**: ARM assigns lower numbers to *higher* hardware priorities (`0` = highest). Configuring a timer ISR at NVIC `1` when `configLIBRARY_MAX_SYSCALL_INTERRUPT_PRIORITY` is `5` lets that ISR bypass `BASEPRI` critical sections and corrupt `pxReadyTasksLists`.
3. **Binary Semaphore Priority Inversion**: Guarding a shared SPI bus with a binary semaphore instead of `xSemaphoreCreateMutex()` allowed a medium-priority telemetry task to preempt the low-priority bus holder indefinitely, starving the high-priority control loop until the Independent Watchdog reset the board.
4. **Unclocked Peripheral `PRECISERR` BusFault**: Writing a UART/TIM register before enabling its RCC clock bit triggers an immediate HardFault (`SCB->CFSR` `BFARVALID` pointing straight at the peripheral base address).

## 4. 2026–2040 Embedded Safety & Architecture Standards
- **MISRA C:2023 / 2025 Discipline**: Use fixed-width `<stdint.h>` types, unsigned constants (`1UL << 7`) for bit-shifts, `volatile` only on MMIO/shared flags (plus `__DMB()`/`__DSB()` barriers), and verify every FreeRTOS/HAL return status.
- **Cortex-M33 TrustZone & MPU Isolation**: Enforce hardware stack limits (`PSPLIM`), place task/DMA guards in MPU regions, and verify signed firmware images (ECDSA P-256 / Ed25519 via MCUboot) with atomic A/B rollback before locking SWD debug ports.
- **Host-Testable State Machines**: Isolate register pokes behind thin `hal_*.c` adapters so protocol parsers, CRC checks, and PID control loops run on desktop CI under `-fsanitize=address,undefined` before touching silicon.

```c
#include <stdint.h>
#include <stdbool.h>

#define UART_SR   (*(volatile uint32_t *)0x40013800UL)
#define UART_DR   (*(volatile uint32_t *)0x40013804UL)
#define UART_TXE  (1UL << 7)

bool uart_write_byte_bounded(uint8_t byte, uint32_t max_polls) {
    while ((UART_SR & UART_TXE) == 0UL) {
        if (max_polls == 0UL) {
            return false;
        }
        --max_polls;
    }
    UART_DR = (uint32_t)byte;
    return true;
}
```

## 5. Deep Reference Guides
- Cortex-M7/M33 DMA D-Cache coherency, 32-byte padding rules, and MPU non-cacheable sections: [references/dma-cache-and-mpu.md](references/dma-cache-and-mpu.md)
- FreeRTOS NVIC `BASEPRI` traps, priority-inheritance mutexes, `CFSR` HardFault triage, and MISRA C:2023/2025 checklists: [references/freertos-determinism-and-misra.md](references/freertos-determinism-and-misra.md)

## 6. Verification Gates & Commands
```bash
arm-none-eabi-gcc -Wall -Wextra -Werror -pedantic -Wconversion -mcpu=cortex-m7 -c src/driver.c
arm-none-eabi-size build/firmware.elf
```
- **Pass Criteria**: Zero warnings under `-Werror -Wconversion`, Flash/SRAM budgets verified via `arm-none-eabi-size` (stack headroom checked with `configCHECK_FOR_STACK_OVERFLOW = 2` + `uxTaskGetStackHighWaterMark()`), and host-compiled unit tests green under ASan/UBSan.

## 7. Antigravity Workflow Integration
- **Pre-Code `/grill-me`**: Pin down exact MCU silicon & errata revision, RTOS vs bare-metal superloop, cache/MPU availability, memory/WCET budgets, and watchdog/bootloader safety rules before writing drivers.
- **Post-Incident `/learn`**: Record silicon errata workarounds, `CFSR` HardFault root causes, or DMA alignment catches in `learning_proposal.md`.
- **Deep `/boost`**: Trigger `/boost` when hunting intermittent bus faults, subtle ISR/DMA race conditions, or tight fixed-point DSP/control-loop timing overruns.
- **Cross-Domain `/automatic-choose-skills`**: Hand off on-device quantized neural models to `edge-ai-tinyml`, desktop C++ tooling to `modern-cpp`, and post-quantum firmware signing planning to `quantum-computing-readiness`.
