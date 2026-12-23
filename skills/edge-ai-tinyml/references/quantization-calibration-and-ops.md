# INT8/INT4 Quantization, Calibration & Operator Hygiene

## 1. Exact Fixed-Point Quantization Math in Firmware

Never guess input scaling in C. Read `input->params.scale` and `input->params.zero_point` directly from the loaded flatbuffer (or embed them as compile-time constants emitted during export):

$$q = \text{clamp}\left(\text{round}\left(\frac{x_{\text{real}}}{\text{scale}}\right) + \text{zero\_point},\; -128,\; 127\right)$$

```c
static inline int8_t quantize_f32_to_i8(float x, float scale, int32_t zero_point) {
    int32_t q = (int32_t)lrintf(x / scale) + zero_point;
    if (q < -128) return -128;
    if (q > 127)  return 127;
    return (int8_t)q;
}
```
If your sensor emits `uint8_t` pixels `[0..255]` and the model expects `int8_t` quantized with `scale = 1/255.0` and `zero_point = -128`, converting is a single bitwise `uint8 ^ 0x80`—zero floating-point division needed on Cortex-M0+/M4!

## 2. PTQ vs. QAT vs. `W4A8` Sub-Byte Rules

| Technique | Footprint Savings | Accuracy Risk | When to Use |
|---|---|---|---|
| **Full INT8 PTQ** | 4x weights & activations | `< 1–2%` drop if calibrated properly | Default for Conv/DepthwiseConv/MLP audio & IMU models |
| **QAT (Quantization-Aware Training)** | 4x weights & activations | Recovers near-FP32 accuracy | Aggressive depthwise separable / MobileNet architectures or noisy sensors |
| **`W4A8` (INT4 Weights, INT8 Acts)** | ~7–8x weight Flash compression | Higher sensitivity on small channels | Fitting larger KWS/vision transformers into Flash-tight MCUs via CMSIS-NN / Ethos-U85 |

**Calibration Dataset Rules**:
- Never pass fewer than 100 samples or only "clean" lab samples.
- Include full dynamic range: loud ambient noise + silence for KWS, peak vibration spikes for predictive maintenance, and saturated lighting for vision.
- Avoid `LeakyReLU`, `Swish/SiLU`, or exotic normalization layers on ultra-tiny MCUs—stick to `ReLU`, `ReLU6`, `DepthwiseConv2D`, `Conv2D`, `FullyConnected`, `AveragePool2D`, and `Softmax` so 100% of ops hit CMSIS-NN SIMD or Ethos-U hardware paths.

## 3. Sizing `MicroMutableOpResolver<N>`

`AllOpsResolver` links ~100+ kernel implementations into Flash. Replace it with exact template count `N`:
1. Export model and print unique opcodes in Python (`tf.lite.experimental.Analyzer.analyze(model_content=tflite_int8)`).
2. Register only those exact ops in `MicroMutableOpResolver<N>`.
3. Run unit test verifying `AllocateTensors() == kTfLiteOk` and zero `MissingOp` logs.
