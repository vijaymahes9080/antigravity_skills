---
name: edge-ai-tinyml
description: Deploy machine learning models on resource-constrained microcontrollers and edge devices using TinyML, TensorFlow Lite Micro, INT8 post-training quantization, and CMSIS-NN hardware acceleration.
---

# Master Edge AI & TinyML Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Embedded Systems & Edge Artificial Intelligence
- **Target Roles**: Edge AI Engineer, Embedded Systems Engineer, IoT ML Specialist
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"edge ai"`, `"tinyml"`, `"tensorflow lite micro"`, `"tflite micro"`, `"int8 quantization"`, `"cmsis-nn"`, `"microcontroller ml"`, `"edge impulse"`.
- **Contextual Inferences**: Keyword spotting, anomaly detection, or sensor classification on MCUs with `< 512KB` SRAM.
- **Chained Predecessors**: `embedded-firmware-c`, `task-decomposition`.
- **Explicit Exclusions**:
  - Multi-billion parameter LLM serving on cloud GPUs.
  - Standard desktop/server deep learning training without embedded memory/flash constraints.

## 3. Real-Time Execution & Research Workflow
1. **Live Docs & Toolchain/Constraint Inspection**:
   - Use `search_web` to check latest TFLite Micro (`tflite-micro`) supported kernel ops and CMSIS-NN release notes for the target Cortex-M core.
   ```bash
   python -c "import tensorflow as tf; print('TF:', tf.__version__)"
   arm-none-eabi-gcc --version
   ```
   - Record target MCU Flash (ROM), SRAM budget (e.g., 64KB–256KB), and clock speed.
2. **Model Architecture Pruning**:
   - Restrict layers to TinyML-supported kernels (`DepthwiseConv2D`, `Conv2D`, `FullyConnected`, `MaxPool2D`, `Softmax`). Replace unsupported ops (e.g. `LeakyReLU`) with `ReLU`.
3. **Full Integer Quantization (INT8)**:
   - Calibrate with a representative dataset generator and enforce pure integer ops:
     ```python
     converter = tf.lite.TFLiteConverter.from_saved_model("saved_model")
     converter.optimizations = [tf.lite.Optimize.DEFAULT]
     converter.representative_dataset = representative_data_gen
     converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
     converter.inference_input_type = tf.int8
     converter.inference_output_type = tf.int8
     tflite_int8 = converter.convert()
     ```
4. **C Header Generation & Static Arena Allocation**:
   - Convert flatbuffer to C array: `xxd -i model_int8.tflite > model_data.h`.
   - Allocate static BSS tensor arena (`alignas(16) uint8_t tensor_arena[kTensorArenaSize];`)—never use `malloc`/`new`.
5. **CMSIS-NN Hardware Acceleration**:
   - Compile with `-DARM_MATH_DSP -DCMSIS_NN` to enable SIMD acceleration on Cortex-M4/M7/M33.

```cpp
#include "tensorflow/lite/micro/micro_mutable_op_resolver.h"
#include "tensorflow/lite/micro/micro_interpreter.h"
#include "model_data.h"

constexpr int kTensorArenaSize = 40 * 1024;
alignas(16) uint8_t tensor_arena[kTensorArenaSize];

TfLiteStatus RunInference(const int8_t* sensor_in, int8_t* scores_out, size_t out_len) {
    const tflite::Model* model = tflite::GetModel(g_model_data);
    tflite::MicroMutableOpResolver<4> resolver;
    resolver.AddDepthwiseConv2D();
    resolver.AddFullyConnected();
    resolver.AddSoftmax();
    resolver.AddReshape();

    tflite::MicroInterpreter interpreter(model, resolver, tensor_arena, kTensorArenaSize);
    if (interpreter.AllocateTensors() != kTfLiteOk) return kTfLiteError;

    TfLiteTensor* input = interpreter.input(0);
    memcpy(input->data.int8, sensor_in, input->bytes);
    if (interpreter.Invoke() != kTfLiteOk) return kTfLiteError;

    TfLiteTensor* output = interpreter.output(0);
    memcpy(scores_out, output->data.int8, out_len);
    return kTfLiteOk;
}
```

## 4. Efficiency, Effectiveness & Creativity
- **Selective Op Resolver**: Use `MicroMutableOpResolver<N>` instead of `AllOpsResolver` to strip unused kernels and save 50–150KB of Flash.
- **Early-Exit / Cascade Gating**: Run a tiny `< 5KB` wake-word or threshold detector continuously on low-power sleep, waking the larger classifier only on trigger events to extend battery life 5–10×.
- **On-Device Privacy**: Process raw microphone/accelerometer/camera feeds strictly in-memory on the MCU; transmit only compact classification events.

## 5. Verification Gates & Quality Standards
- **Quantization Accuracy Gate**: Compare Float32 vs. INT8 accuracy on the validation set; degradation must be `< 2%`.
- **Binary & Arena Gate**:
  ```bash
  ls -lh model_int8.tflite
  arm-none-eabi-size firmware.elf
  ```
  Verify `AllocateTensors()` succeeds and `interpreter.arena_used_bytes() <= kTensorArenaSize`.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Using `AllOpsResolver` in production firmware (bloats Flash).
- **Anti-Pattern**: Dynamic heap allocation for `tensor_arena` (causes fragmentation/hardfaults).
- **Edge Case**: `AllocateTensors()` fails—increase `kTensorArenaSize` in 4KB increments or inspect `arena_used_bytes()` during host-side TFLite Micro simulation.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Power & Memory Are Law**: Design strictly within SRAM/Flash/mJ budgets first—INT8/INT4 post-training quantization or quantization-aware training with representative calibration data prevents silent accuracy collapse.
- **Deterministic Latency**: Benchmark worst-case cycle counts on actual silicon (CMSIS-NN / NPU), eliminating heap allocation and dynamic shapes in the hot loop.
- **Field Observability**: Ship compact anomaly counters and signed OTA rollback so fleet models evolve safely over a decade-long hardware lifecycle.
