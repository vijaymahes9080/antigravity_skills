# Cortex-M, CMSIS-NN, Arm Ethos-U & ExecuTorch Deployment

## 1. Static Arena Geometry & Alignment

- **Zero Heap Allocation**: Allocate `tensor_arena` statically in `.bss` (`alignas(16) uint8_t tensor_arena[kTensorArenaSize];`).
- **Peak Liveness Check**: After `interpreter.AllocateTensors()`, inspect `interpreter.arena_used_bytes()`. Size `kTensorArenaSize` to `arena_used_bytes() + 2–4 KB` headroom rather than guessing 128 KB blindly, and verify `AllocateTensors()` runs once during init rather than inside the sensor ISR loop!
- **DMA Alignment**: Align both `tensor_arena` and peripheral ping-pong DMA buffers to 16 bytes (32 bytes on Cortex-M7/M55 with D-cache) and invalidate D-cache (`SCB_InvalidateDCache_by_Addr`) before reading DMA-written sensor samples.

## 2. CMSIS-NN SIMD & Arm Ethos-U Vela Compilation

- **Cortex-M4/M7/M33 (DSP SIMD)**: Compile with `-DARM_MATH_DSP -DCMSIS_NN -O3` so 4x `int8` MACs pack into single-cycle `__SMLAD` hardware instructions.
- **Cortex-M55 / M85 (Helium MVE)**: Enable `-march=armv8.1-m.main+mve.fp+fp.dp` to unlock 128-bit vector lanes.
- **Arm Ethos-U55 / U65 / U85**: Compile the quantized `.tflite` through **Arm Vela** before embedding as C headers:
  ```bash
  vela model_int8.tflite \
    --accelerator-config ethos-u55-128 \
    --optimise Performance \
    --memory-mode Shared_Sram \
    --output-dir build_vela/
  ```
  Verify Vela's summary report shows `> 95%` NPU operator coverage; a single unsupported op in the middle of the graph forces costly SRAM-to-CPU synchronization bounces.

## 3. ExecuTorch `.pte` Embedded Path

When authoring models natively in PyTorch (`torch.export` + `Xnnpack` or Arm Cortex-M/Ethos-U backend):
1. Apply PyTorch 2 `pt2e` quantization (`prepare_pt2e` -> calibrate -> `convert_pt2e`) targeting `ArmQuantizer`.
2. Lower via `to_edge_transform_and_lower` with the Ethos-U/TOSA partitioner into a `.pte` flatbuffer.
3. Allocate ExecuTorch `MemoryAllocator` over a fixed static SRAM buffer (zero `malloc` in `arm_executor_runner`).

## 4. Silicon Profiling & Field Lifecycle

- **Cycle-Accurate Profiling**: Measure inference cycles on real hardware via ARM CoreSight `DWT->CYCCNT` (avoiding `printf` inside timed windows).
- **Cascade Wake-Up Architecture**: Run an ultra-lightweight `< 5 KB` DSP/RMS energy gate or tiny 2-layer detector on low-power interrupt wake; invoke the full NPU classifier only on candidate events.
- **OTA & Fleet Resilience**: Sign model binaries separately or inside **MCUboot** A/B slots with automatic rollback if watchdog or inference sanity checks trip after update, and emit compact `uint32` anomaly/confidence histograms rather than raw sensor audio/video.
