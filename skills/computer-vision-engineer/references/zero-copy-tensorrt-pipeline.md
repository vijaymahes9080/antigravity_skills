# Zero-Copy TensorRT 10, CUDA Graphs & ONNX Runtime Execution

## 1. Eliminating Host-Device Ping-Pong

Traditional Python pipelines waste 30–60% of frame budget on `cv2` CPU allocations and synchronous `cudaMemcpy` calls. Keep tensors resident on GPU across stages:

1. **Pinned Host or Direct GPU Decode**: Use `nvdec` / GStreamer `nvv4l2decoder` (or `cudaHostAlloc` pinned buffers if CPU decode is unavoidable).
2. **Fused Preprocessing Kernel**: Run letterbox resize, BGR->RGB swap, `[0, 1]` normalization, and FP16/NHWC->NCHW conversion in a single CUDA/Triton/DALI kernel instead of five sequential CPU OpenCV passes.
3. **Device-Pointer Handoff**: Pass GPU pointers directly from detector output to SAM 2 / VLM RoI crops without round-tripping through `.cpu().numpy()`.

## 2. TensorRT 10 `enqueueV3` & CUDA Graph Capture

TensorRT 10 removes legacy `enqueueV2` implicit bindings and executes via explicit tensor addresses:

```cpp
// Static bucketed shapes allow full CUDA Graph capture without dynamic-shape rebuilds.
context->setTensorAddress("images", d_input);
context->setTensorAddress("output0", d_output);

// Warm up once so TRT allocates internal workspace before graph capture.
context->enqueueV3(stream);
cudaStreamSynchronize(stream);

cudaGraph_t graph;
cudaGraphExec_t graphExec;
cudaStreamBeginCapture(stream, cudaStreamCaptureModeGlobal);
context->enqueueV3(stream);
cudaStreamEndCapture(stream, &graph);
cudaGraphInstantiate(&graphExec, graph, nullptr, nullptr, 0);

// Hot loop: single microsecond-scale driver launch per frame.
cudaGraphLaunch(graphExec, stream);
```

**Bucketed Static Shapes**: If object counts vary per frame (e.g., SAM 2 prompts `1..N`), pad prompt tensors to fixed buckets (`N in {8, 32, 64}`) with attention masks rather than rebuilding TensorRT optimization profiles on every frame.

## 3. ONNX Runtime `IoBinding` Zero-Copy Pattern

When executing ONNX models on CUDA/TensorRT Execution Providers, `session.run()` copies NumPy inputs to GPU and outputs back to CPU on every call. Replace it with `io_binding`:

```python
import numpy as np
import onnxruntime as ort

session = ort.InferenceSession(
    "model_fp16.onnx",
    providers=[
        ("TensorrtExecutionProvider", {"trt_fp16_enable": True, "trt_engine_cache_enable": True}),
        "CUDAExecutionProvider",
        "CPUExecutionProvider",
    ],
)

io_binding = session.io_binding()
input_ort = ort.OrtValue.ortvalue_from_numpy(np.empty((1, 3, 640, 640), dtype=np.float32), "cuda", 0)
output_ort = ort.OrtValue.ortvalue_from_shape_and_type([1, 84, 8400], np.float32, "cuda", 0)

io_binding.bind_ortvalue_input("images", input_ort)
io_binding.bind_ortvalue_output("output0", output_ort)
session.run_with_iobinding(io_binding)
```

- Always set `trt_engine_cache_enable: True` with a persistent volume path; cold TensorRT engine compilation can take 2–8 minutes and trigger container health-check kills on startup.

## 4. Bounded Multi-Stream Capture & Watchdog Hygiene

- **Drop-Oldest Ring Buffer**: Never use an unbounded `queue.Queue()` between camera reader threads and GPU workers. Keep `maxsize=2` and evict the oldest stale frame on put so live latency stays bounded instead of drifting behind real time by 30 seconds.
- **Motion Gating for Heavy Models**: Compute a cheap downscaled grayscale frame delta (`160x90`, `< 0.1 ms` CPU) or optical-flow magnitude; skip SAM 2 / VLM calls when scenes are static, cutting GPU power and cost by 3–10x on fixed security/inspection cameras.
- **Watchdog Timeouts**: Set OpenCV `CAP_PROP_OPEN_TIMEOUT_MSEC=3000` and `CAP_PROP_READ_TIMEOUT_MSEC=2000`, and reconnect with exponential backoff + jitter on consecutive frame failures.
