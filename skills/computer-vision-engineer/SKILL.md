---
name: computer-vision-engineer
description: Production computer vision engineering with OpenCV, PyTorch Vision, YOLO11/YOLO12, SAM 2, ONNX Runtime, TensorRT 10, CUDA Graphs, and zero-copy real-time video pipelines.
---

# Computer Vision Engineering

## Core Mental Model: The Photon-to-Polygon Latency Budget

Treat every real-time vision system as a deterministic, zero-copy directed acyclic graph from camera DMA to calibrated world coordinates. Beginners benchmark `model(tensor)` in isolation and wonder why a 4 ms detector runs at 11 FPS in production: CPU-side `cv2.resize` + BGR-to-RGB copies, GIL-bound Python queues, dynamic tensor shapes preventing CUDA Graph replay, and uncalibrated extrinsics dominate end-to-end latency and accuracy. Keep pixels in pinned host memory or GPU VRAM from decode through NMS, cache static encoders across video frames, and verify physical world coordinates against real lens noise before wiring downstream actuators or alerts.

## Activation & Scope Boundaries

- **Activate for**: Object detection (YOLO11/YOLO12), segmentation/tracking (SAM 2), TensorRT 10 / ONNX Runtime GPU inference, multi-camera video analytics, VLM region reasoning (Florence-2, Qwen2.5-VL), camera calibration, and synthetic/hard-negative data loops.
- **Route elsewhere**:
  - Bare-metal `< 512 KB` MCU vision or CMSIS-NN INT8 deployment -> [`edge-ai-tinyml`](../edge-ai-tinyml/SKILL.md).
  - LLM/VLM multi-tenant serving, KV-cache sizing, and vLLM batching -> [`ai-inference-infrastructure`](../ai-inference-infrastructure/SKILL.md).
  - Video editing, FFmpeg transcoding, loudness normalization, or marketing reels -> [`video-edit-and-generator`](../video-edit-and-generator/SKILL.md).
  - Synthetic dataset schema contracts or PyTorch training seed lineage -> [`reproducible-data-science`](../reproducible-data-science/SKILL.md).

## 30-Year Veteran War Stories & Non-Obvious Failure Modes

1. **The Silent BGR/RGB & BT.601/BT.709 Skew**: An industrial defect detector passed every tensor-shape unit test yet lost 18 mAP points in production because GStreamer decoded RTSP H.264 frames in BT.709 limited-range `[16..235]` YUV while OpenCV's training pipeline assumed BT.601 full-range `[0..255]` BGR. Always validate channel order and luma range on decoded frames before trusting confidence scores.
2. **Letterbox Sub-Pixel Off-by-One Drift**: Computing symmetric padding with integer floor `(target - new_w) // 2` while inverting with floating-point `pad = (target - new_w) / 2` shifts 12 px defects by 1–2 px at 4K->640x640, missing robotic pick targets and failing IoU gates. Persist exact `(scale, pad_left, pad_top)` per frame and clip boxes to source bounds.
3. **Host-Dispatch Bottleneck Under High FPS**: At >120 FPS across 4 streams, issuing dozens of sequential CUDA kernels and `cudaMemcpy` calls from Python wastes 30–40% of GPU frame time in CPU launch overhead. Lock bucketed static shapes, switch TensorRT 10 to `IExecutionContext::enqueueV3`, and capture the preprocess->infer->postprocess chain into a CUDA Graph.
4. **Unbounded Decode Queues & Silent Freeze**: `cv2.VideoCapture.read()` blocks indefinitely on flaky PoE RTSP drops unless backed by a dedicated reader thread with `CAP_PROP_OPEN_TIMEOUT_MSEC` / `CAP_PROP_READ_TIMEOUT_MSEC`, a drop-oldest `maxsize=2` ring buffer, and watchdog reconnection.

## 2026–2040 Production Architecture

```text
[RTSP / V4L2 / NVDEC] -> [Pinned Ring Buffer / NVMM GPU Surface]
        |
        v (Fused CUDA / Triton Letterbox + BGR2RGB + FP16 Cast)
[YOLO11 TRT 10 Engine] ---> [SAM 2 Image Encoder (Cached) + Memory Decoder]
        |                                  |
        +-----> [GPU-Side NMS + Mask] <----+
                        |
                        v (RoIAlign Crop in VRAM — Zero Host Copy)
        [Compact VLM via ORT IoBinding / TRT-LLM] -> [Calibrated World JSON + C2PA Audit]
```

- **Modern Detection + Prompted Segmentation**: Pair fast YOLO11/YOLO12 proposals with SAM 2 decomposed into a cached hierarchical image encoder and lightweight memory-attention mask decoder, avoiding heavy full-frame transformer passes on static scenes via motion gating.
- **Zero-Copy Bridging**: Use ONNX Runtime `IoBinding` (binding CUDA device pointers directly) or TensorRT 10 `setTensorAddress()` so masks and crops move between detectors, segmenters, and VLMs without touching host RAM.
- **2026+ Trust & Privacy Invariants**: Redact faces and license plates in VRAM before any disk write or egress, and attach C2PA provenance metadata when frames serve legal, safety, or evidentiary workflows.

## Execution Workflow & Verification Gates

### Step 1: Probe Hardware, Providers & Color Pipeline
```bash
python -c "import cv2, onnxruntime as ort; print('cv2:', cv2.__version__, 'ort:', ort.__version__, 'providers:', ort.get_available_providers())"
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader 2>/dev/null || echo "CPU-only host"
```
Use `opencv-python-headless` in containers and `search_web` when pinning `tensorrt`, `onnxruntime-gpu`, or `ultralytics` CUDA/cuDNN compatibility matrices.

### Step 2: Enforce Deterministic Preprocessing & ORT IoBinding
```python
import cv2
import numpy as np
import onnxruntime as ort


def letterbox_with_meta(
    bgr: np.ndarray, dst_hw: tuple[int, int] = (640, 640), fill: int = 114
) -> tuple[np.ndarray, float, tuple[int, int]]:
    if bgr is None or bgr.size == 0:
        raise ValueError("Corrupt or empty frame received from capture source")
    src_h, src_w = bgr.shape[:2]
    dst_h, dst_w = dst_hw
    scale = min(dst_w / src_w, dst_h / src_h)
    new_w, new_h = int(round(src_w * scale)), int(round(src_h * scale))
    pad_x, pad_y = (dst_w - new_w) // 2, (dst_h - new_h) // 2

    resized = cv2.resize(bgr, (new_w, new_h), interpolation=cv2.INTER_LINEAR)
    canvas = np.full((dst_h, dst_w, 3), fill, dtype=np.uint8)
    canvas[pad_y : pad_y + new_h, pad_x : pad_x + new_w] = resized
    rgb = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)
    chw = np.transpose(rgb.astype(np.float32) / 255.0, (2, 0, 1))
    return np.ascontiguousarray(chw[None, ...]), scale, (pad_x, pad_y)
```

### Step 3: Quantitative Acceptance Gates
- **Color & Box Round-Trip Gate**: Inject a synthetic frame with known red/blue patches and exact ground-truth pixel boxes, run `letterbox_with_meta` -> inference -> coordinate inversion, and assert `IoU >= 0.99` and zero RGB/BGR channel inversion.
- **Tail-Latency & VRAM Leak Gate**: Benchmark 100 warmup + 500 live frames tracking **end-to-end** (`decode -> preprocess -> infer -> NMS -> postprocess`) P95 latency (`<= budget ms`) and steady-state RSS/VRAM delta (`< 5 MB` drift over 1,000 frames).

## Deep References

- Read [references/zero-copy-tensorrt-pipeline.md](references/zero-copy-tensorrt-pipeline.md) for TensorRT 10 `enqueueV3` + CUDA Graph capture, ONNX Runtime `IoBinding`, and bounded multi-stream capture patterns.
- Read [references/camera-calibration-and-evaluation.md](references/camera-calibration-and-evaluation.md) for lens distortion correction, homography/PnP world projection, BT.601/BT.709 color checks, and size-stratified mAP hard-negative loops.

## Workflow Command Hooks

- **`/grill-me`**: Before building a vision pipeline, clarify one decision at a time: (1) target P95 end-to-end latency and camera FPS/resolution (default: 30 FPS @ 1080p, P95 <= 33 ms), (2) target silicon (Jetson Orin INT8 / discrete GPU FP16 / CPU), (3) whether outputs stay in 2D pixel space or require metric 3D/world coordinates, and (4) PII/blurring or audit-retention requirements.
- **`/boost`**: Escalate when debugging subtle CUDA Graph capture invalidations, multi-camera frame-sync drift, TensorRT INT8 PTQ calibration collapses on small defects, or SAM 2 memory-bank OOM growth on infinite streams.
- **`/learn`**: Capture every resolved camera-driver quirk (e.g., V4L2/GStreamer BT.709 mismatch, specific TensorRT plugin version bug, or lighting-shift false positive cluster) as a regression fixture with an encoded test image.
- **`/automatic-choose-skills`**: Hand off MCU-constrained deployment to `edge-ai-tinyml`, high-throughput server batching/VLM serving to `ai-inference-infrastructure`, training dataset lineage to `reproducible-data-science`, and PII/biometric redaction compliance to `privacy-engineering`.
