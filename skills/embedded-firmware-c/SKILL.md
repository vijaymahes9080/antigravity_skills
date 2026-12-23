---
name: embedded-firmware-c
description: Embedded C and firmware engineering for ARM Cortex-M microcontrollers, FreeRTOS task scheduling, hardware register manipulation, SPI/I2C/UART protocols, and deterministic low-power design.
---

# Master Embedded Systems & ARM Cortex-M Firmware Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Embedded Systems & Hardware-Software Co-Design
- **Target Roles**: Embedded Firmware Engineer, IoT Systems Architect, Real-Time Systems Engineer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: "embedded c", "firmware", "arm cortex", "freertos", "microcontroller", "spi i2c uart", "register level programming", "stm32", "esp32", "nrf52".
- **Contextual Inferences**: Bare-metal C repositories, HAL/LL drivers, `FreeRTOSConfig.h`, `.ld` linker scripts, Keil/PlatformIO/CMake embedded targets.
- **Chained Predecessors**: `task-decomposition`, `root-cause-debugging`.
- **Explicit Exclusions**:
  - Do NOT use for high-level web applications, cloud container orchestration, or managed runtimes (Node.js/Python) on full OSes.

## 3. Real-Time Execution & Research Workflow

### Step 1: Toolchain, Target & Live Errata Inspection
- Verify compiler, linker scripts, and RTOS configuration non-destructively:
  ```bash
  arm-none-eabi-gcc --version 2>/dev/null || echo "GCC ARM toolchain not in path"
  openocd --version 2>/dev/null; st-info --probe 2>/dev/null
  find . -name "*.ld" -o -name "FreeRTOSConfig.h" 2>/dev/null
  ```
- Use `search_web` to check silicon errata sheets (e.g., STM32/nRF52/ESP32 peripheral bugs) and exact CMSIS/HAL register bitfields before writing low-level workarounds.

### Step 2: Clock Tree & Peripheral Initialization
- Configure PLL and AHB/APB bus prescalers for deterministic `SysTick` timing.
- Enable peripheral clocks in RCC before accessing any peripheral register.

### Step 3: Deterministic Memory & ISR Architecture
- Forbid dynamic allocation (`malloc`/`free`) in real-time control loops; use static ring buffers and `xTaskCreateStatic`.
- Keep ISRs minimal: clear hardware interrupt flags, push data to a ring buffer/queue, and defer processing via `xSemaphoreGiveFromISR` / `xQueueSendFromISR`.
  ```c
  #include <stdint.h>

  #define UART_STATUS_REG   (*(volatile uint32_t *)(0x40013800UL))
  #define UART_DATA_REG     (*(volatile uint32_t *)(0x40013804UL))
  #define UART_TXE_FLAG     (1U << 7)

  void UART_TransmitByte(uint8_t data, uint32_t timeout_cycles) {
      while (!(UART_STATUS_REG & UART_TXE_FLAG)) {
          if (--timeout_cycles == 0U) { return; } // Bounded wait, no infinite hang
      }
      UART_DATA_REG = data;
  }
  ```

### Step 4: DMA, Watchdog & Low-Power Integration
- Offload high-throughput SPI/I2C/UART transfers to DMA to minimize CPU polling.
- Refresh Independent Watchdog (IWDG) in a supervised health-check task; enter Sleep/Stop modes in `vApplicationIdleHook()`.

## 4. Efficiency, Effectiveness & Creativity
- **Static Analysis First**: Compile with `-Wall -Wextra -Werror -pedantic -Wconversion` to catch signed/unsigned and width-truncation bugs at compile time.
- **Hardware-in-the-Loop (HIL) & Semihosting**: Use SWO/RTT (Segger RTT) for non-blocking microsecond-level trace logging instead of blocking `printf` over UART.
- **MISRA-C Discipline**: Enforce `<stdint.h>` fixed-width types (`uint8_t`, `uint32_t`) and `volatile` on all memory-mapped registers.

## 5. Verification Gates & Quality Standards
- **Zero-Warning Build Gate**: `arm-none-eabi-gcc` compiles with zero warnings under `-Wall -Wextra -Werror`.
- **Memory Budget Gate**: Inspect Flash (`.text` + `.rodata`) and SRAM (`.data` + `.bss`) usage:
  ```bash
  arm-none-eabi-size build/firmware.elf
  ```
- **Stack Safety Gate**: `configCHECK_FOR_STACK_OVERFLOW = 2` enabled with `vApplicationStackOverflowHook()` implemented.

## 6. Anti-Patterns & Edge Cases
- **Blocking in ISRs**: Calling `vTaskDelay()`, `printf()`, or unbounded `while` loops inside an ISR—causes priority inversion or system lockup.
- **Missing `volatile`**: Compiler optimizes away polling loops on hardware status registers.
- **HardFault Debugging**: Inspect `LR`, `MSP`/`PSP`, and `CFSR` (Configurable Fault Status Register) to isolate unaligned access, bus faults, or stack overflows.
- **Production Security**: Verify ECDSA P-256 firmware signatures in Secure Boot and disable JTAG/SWD in production option bytes.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Determinism Over Cleverness**: Avoid unbounded heap allocation in real-time loops, keep ISRs ultra-short (defer work to FreeRTOS tasks/queues), and treat volatile/memory barriers with surgical precision.
- **Hardware-First Defensive Design**: Configure watchdogs, brown-out detection, CRC-protected storage, and fail-safe bootloaders with atomic A/B rollback for field reliability.
- **Host-Testable Core**: Decouple hardware registers behind thin HAL interfaces so protocol/state-machine logic runs under unit tests on desktop CI.
