# Cortex-M7 / M33 DMA D-Cache Coherency & MPU Protection

## 1. The Bus-Matrix Hazard

On Cortex-M7 (and cache-equipped Cortex-M33) cores, DMA engines read and write **physical SRAM** directly across the AHB/AXI bus matrix, bypassing the CPU's Data Cache (D-Cache). If cache lines are not synchronized or isolated, DMA silently transmits stale TX bytes or CPU reads stale RX bytes—and bugs vanish whenever a debugger halts or `printf` shifts timing.

### Exact Cache Maintenance Sequence
1. **DMA TX (CPU writes RAM -> DMA reads RAM)**:
   - CPU fills buffer.
   - Execute `__DSB();` and `SCB_CleanDCache_by_Addr(tx_buf, tx_len_padded);` **before** arming the DMA channel so dirty cache lines flush to SRAM.
2. **DMA RX (Peripheral -> DMA writes RAM -> CPU reads RAM)**:
   - **Invalidate** (`SCB_InvalidateDCache_by_Addr(rx_buf, rx_len_padded);`) **before** starting RX (to discard any dirty cache lines that might evict onto the DMA buffer mid-transfer!) AND **after** the DMA transfer-complete interrupt before CPU reads.

## 2. The 32-Byte Alignment & Padding Invariant

Cortex-M7/M33 D-Cache lines are **32 bytes** wide. Calling `SCB_InvalidateDCache_by_Addr()` on an unaligned or unpadded buffer invalidates adjacent variables sharing that 32-byte cache line—silently destroying neighboring globals or stack frames!

```c
#include <stdint.h>
#include <stdalign.h>

#define DCACHE_LINE_BYTES 32U
#define DMA_PAD_SIZE(n)   (((n) + (DCACHE_LINE_BYTES - 1U)) & ~(DCACHE_LINE_BYTES - 1U))

/* Safe DMA RX buffer: 32-byte aligned start and 32-byte multiple size */
alignas(DCACHE_LINE_BYTES) static uint8_t s_spi_rx_buf[DMA_PAD_SIZE(250)];
```
- **Never share a cache line** between a DMA-owned buffer and CPU-written control flags (`volatile bool rx_done`). Put DMA buffers in dedicated aligned arrays or a separate linker section.

## 3. Alternative: Non-Cacheable MPU Regions

For small, high-frequency control rings (Ethernet/USB DMA descriptors, UART ring buffers), explicit cache calls add complexity and risk:
- Place descriptors in a dedicated `.dma_nc` linker section in SRAM.
- Configure an ARM MPU region covering `.dma_nc` with **`TEX=1, C=0, B=0, S=1`** (Normal Non-Cacheable, Shareable on ARMv7-M) or equivalent **`MAIR` Normal Non-Cacheable** attribute on ARMv8-M (Cortex-M33), followed by `__DSB(); __ISB();`.
- Keep large bulk buffers (audio/camera frames) cacheable with aligned `SCB_*DCache_by_Addr` so CPU DSP loops run at full cache speed.
