---
name: edge-ai-tinyml
description: Deploy machine learning on microcontrollers and edge NPUs using LiteRT for Microcontrollers (TFLite Micro), ExecuTorch, INT8/INT4 quantization, CMSIS-NN, and Arm Ethos-U.
---

# Edge AI & TinyML Engineering

## Core Mental Model: Static-Arena Determinism & Energy-Per-Inference Accounting

On `< 512 KB` SRAM microcontrollers and micro-NPUs, memory is a compile-time geometry problem and battery life is governed by wakeup duty cycle (`mJ / inference`), not average FLOPs. Peak tensor liveness determines your static BSS `tensor_arena` size, every dynamic `malloc()` is a delayed hardfault, and a `10x` larger model that triggers 10x less often via a `< 5 KB` wake cascade beats a medium continuous model on multi-year coin-cell budgets. Lock quantization scales and zero-points rigorously between Python training and C firmware, and profile cycle counts (`DWT->CYCCNT`) on actual silicon before shipping.

## Activation & Scope Boundaries

- **Activate for**: Microcontroller ML (`< 1 MB` SRAM), LiteRT for Microcontrollers (TFLite Micro `.tflite`), ExecuTorch Cortex-M/Ethos-U (`.pte`), INT8 PTQ/QAT and `W4A8` (INT4 weights / INT8 activations), CMSIS-NN DSP/Helium kernels, Arm Ethos-U55/U65/U85 Vela compilation, keyword spotting, and sensor anomaly detection.
- **Route elsewhere**:
  - Discrete/Jetson GPU vision pipelines (YOLO11/SAM 2/TensorRT 10) -> [`computer-vision-engineer`](../computer-vision-engineer/SKILL.md).
  - Bare-metal MCU bring-up, RTOS scheduling, SPI/I2C/DMA drivers, and low-power sleep HALs -> [`embedded-firmware-c`](../embedded-firmware-c/SKILL.md).
  - Host-side dataset validation and deterministic training pipelines -> [`reproducible-data-science`](../reproducible-data-science/SKILL.md).
  - Edge PII/voice privacy compliance and local-only consent guarantees -> [`privacy-engineering`](../privacy-engineering/SKILL.md).

## 30-Year Veteran War Stories & Non-Obvious Failure Modes

1. **The Quantization Zero-Point & Scaling Illusion**: A vibration classifier trained on `[-1.0, 1.0]` normalized floats passed host accuracy tests, yet predicted a single class with 99% confidence on the STM32 board because the C driver cast raw `uint8_t` ADC samples directly to `int8_t` without applying `q = round(x / scale) + zero_point` (or XORing `0x80`). Always generate and unit-test input quantization parameters directly from the exported model header.
2. **Unrepresentative Calibration Clipping**: Calibrating INT8 PTQ on 12 quiet lab samples compressed activation ranges so tightly that real factory motor-startup transients saturated at `+127`, collapsing fault recall from 95% to 31%. Include worst-case dynamic extremes in your 200–500 sample calibration generator—or switch to Quantization-Aware Training (QAT).
3. **`AllOpsResolver` Flash & `malloc` Fragmentation**: Dropping `AllOpsResolver` into prototype firmware silently added 140 KB of unused kernels and pushed BSS past linker limits when BLE OTA buffers grew; meanwhile a custom layer using `new[]` fragmented the heap into a HardFault after 68 hours. Always declare `MicroMutableOpResolver<N>` with exact op counts and static `alignas(16)` arenas.
4. **Unaligned DMA Buffers Crashing CMSIS-NN SIMD**: Passing a 2-byte-offset ring-buffer slice into `arm_convolve_s8` triggered an unaligned access `UsageFault` on Cortex-M4/M33 and tanked Helium MVE vector throughput. Align every arena and sensor input scratch buffer to 16 bytes (`alignas(16)`).

## 2026–2040 Embedded ML Stack

- **Dual Runtime Maturity (LiteRT Micro & ExecuTorch)**: Use **LiteRT for Microcontrollers** (`.tflite` flatbuffers) for mature CMSIS-Pack / Ethos-U Vela pipelines, or **ExecuTorch** (`.pte`) when lowering directly from PyTorch without lossy ONNX/TFLite translation bridges onto Cortex-M / Ethos-U targets.
- **Arm Ethos-U Micro-NPUs & CMSIS-NN Helium**: Offload heavy convolutions/matmuls onto **Ethos-U55 / U65 / U85** via the **Arm Vela** optimizer (`--accelerator-config ethos-u55-128 --memory-mode Shared_Sram`), while CMSIS-NN leverages M-profile Vector Extension (MVE / Helium) on Cortex-M55/M85 for CPU-fallback ops.
- **Sub-Byte `W4A8` Compression & Cascade Gating**: Pack **INT4 weights with INT8 activations** to fit compact keyword/vision transformers inside `< 512 KB` Flash, gated behind an ultra-low-power `< 5 KB` DSP/threshold stage so the NPU sleeps 98% of the time.

## Execution Workflow & Verification Gates

### Step 1: Probe Toolchain, Silicon Budgets & Kernel Support
```bash
python -c "import tensorflow as tf; print('TF:', tf.__version__)" 2>/dev/null || python -c "import torch, executorch; print('PyTorch:', torch.__version__)" 2>/dev/null
arm-none-eabi-gcc --version 2>/dev/null || echo "ARM GCC missing"
```
Record exact MCU SRAM, Flash, clock MHz, and NPU presence before selecting layer widths; use `search_web` to verify current LiteRT Micro / ExecuTorch / Vela supported operator constraints.

### Step 2: Full Integer INT8 Export + Static Firmware Invocation
```python
def export_strict_int8(saved_model_dir: str, rep_dataset_gen) -> bytes:
    import tensorflow as tf

    converter = tf.lite.TFLiteConverter.from_saved_model(saved_model_dir)
    converter.optimizations = [tf.lite.Optimize.DEFAULT]
    converter.representative_dataset = rep_dataset_gen
    converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
    converter.inference_input_type = tf.int8
    converter.inference_output_type = tf.int8
    return converter.convert()
```
```cpp
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
#include "model_data.h"

constexpr int kTensorArenaSize = 48 * 1024;
alignas(16) uint8_t tensor_arena[kTensorArenaSize];

TfLiteStatus RunSensorFrame(const int8_t* quantized_in, int8_t* scores_out, size_t out_bytes) {
    const tflite::Model* model = tflite::GetModel(g_model_data);
    if (model->version() != TFLITE_SCHEMA_VERSION) return kTfLiteError;

    tflite::MicroMutableOpResolver<4> resolver;
    resolver.AddDepthwiseConv2D();
    resolver.AddConv2D();
    resolver.AddFullyConnected();
    resolver.AddSoftmax();

    tflite::MicroInterpreter interpreter(model, resolver, tensor_arena, kTensorArenaSize);
    if (interpreter.AllocateTensors() != kTfLiteOk) return kTfLiteError;

    TfLiteTensor* input = interpreter.input(0);
    memcpy(input->data.int8, quantized_in, input->bytes);
    if (interpreter.Invoke() != kTfLiteOk) return kTfLiteError;

    memcpy(scores_out, interpreter.output(0)->data.int8, out_bytes);
    return kTfLiteOk;
}
```

### Step 3: Quantitative Acceptance Gates
- **Quantized Parity & Bit-Exact Reference Gate**: Compare Float32 vs INT8/`W4A8` validation accuracy (`delta < 2.0%`), and assert host C++ simulator / QEMU output matches on-target MCU output bit-for-bit on 50 golden sensor frames.
- **Static Footprint & Cycle Gate**: Verify `arm-none-eabi-size firmware.elf` fits Flash/SRAM headroom (`interpreter.arena_used_bytes() <= 0.85 * kTensorArenaSize` leaving stack/ISR safety margin) and `DWT->CYCCNT` worst-case cycle latency meets sensor frame period.

## Deep References

- Read [references/quantization-calibration-and-ops.md](references/quantization-calibration-and-ops.md) for INT8 PTQ/QAT, `W4A8` sub-byte packing, fixed-point C quantization math, representative dataset design, and `MicroMutableOpResolver` sizing.
- Read [references/cortex-m-ethos-u-deployment.md](references/cortex-m-ethos-u-deployment.md) for static arena geometry, `alignas(16)` DMA alignment, CMSIS-NN DSP/Helium flags, Arm Vela Ethos-U compilation, ExecuTorch `.pte` workflows, and signed OTA rollback.

## Workflow Command Hooks

- **`/grill-me`**: Before building an edge model or firmware wrapper, lock down one constraint at a time: (1) target MCU/NPU silicon (e.g., Cortex-M4F 256 KB SRAM vs Cortex-M55 + Ethos-U55 — default: Cortex-M33 256 KB SRAM), (2) hard latency and power/battery budget (`ms` and `mJ` per inference), (3) input sensor quantization format (12-bit ADC, 16 kHz PCM audio, or QQVGA RGB565), and (4) OTA model-update & fallback requirements.
- **`/boost`**: Escalate when debugging >2% accuracy collapse under INT8/INT4 quantization, Ethos-U Vela SRAM spilling into slow external flash/PSRAM, or CMSIS-NN cycle bottlenecks inside inner convolution loops.
- **`/learn`**: Document every unsupported-op fallback, quantization scale/zero-point bug, or arena-alignment crash as a reusable host-side C++ golden-vector unit test.
- **`/automatic-choose-skills`**: Hand off FreeRTOS/DMA/SPI sensor drivers and sleep state machines to `embedded-firmware-c`, GPU-class edge vision (Jetson/TensorRT) to `computer-vision-engineer`, training dataset lineage to `reproducible-data-science`, and on-device biometric privacy guarantees to `privacy-engineering`.
