---
name: computer-vision-engineer
description: Computer vision engineering with OpenCV, PyTorch Vision, YOLOv8/v11, ONNX Runtime inference, real-time object detection, segmentation, and edge device optimization.
---

# Master Computer Vision Engineering

## 1. Intended Role & Domain
- **Primary Domain**: Artificial Intelligence, Computer Vision & Real-Time Video Processing
- **Target Roles**: Computer Vision Engineer, Edge AI Engineer, Robotics Software Developer
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"computer vision"`, `"opencv"`, `"yolo"`, `"object detection"`, `"image segmentation"`, `"onnx vision"`, `"real-time video processing"`.
- **Contextual Inferences**: Repositories containing `cv2`, `torchvision`, `ultralytics`, `onnxruntime`, or image/video inference pipelines.
- **Chained Predecessors**: `task-decomposition`.
- **Explicit Exclusions**:
  - Purely natural language text or audio waveform pipelines without image/video inputs.
  - Basic CSS/HTML image styling or responsive web layout tasks.

## 3. Real-Time Execution & Research Workflow
1. **Live Docs & Environment/Hardware Inspection**:
   - Use `search_web` to verify latest `ultralytics`, `onnxruntime`, or TensorRT APIs and known CUDA/cuDNN compatibility matrices before pinning versions.
   ```bash
   python -c "import cv2, onnxruntime as ort; print('OpenCV:', cv2.__version__, 'ORT:', ort.__version__, 'Providers:', ort.get_available_providers())"
   nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv,noheader 2>/dev/null || echo "CPU-only"
   ```
   - Use `opencv-python-headless` in server/container environments to avoid X11/GUI dependency failures.
2. **Aspect-Preserving Preprocessing (Letterboxing)**:
   - Resize with letterboxing (pad with `114` gray) to model input dimensions (e.g. `640x640`), convert BGR→RGB, normalize `[0.0, 1.0]`, and transpose `HWC -> CHW`.
   - Pre-allocate reusable NumPy buffers outside the inner video loop to eliminate per-frame heap allocations.
3. **Model Loading & Hardware Execution**:
   - Initialize ONNX Runtime with ordered execution providers (`['CUDAExecutionProvider', 'CPUExecutionProvider']`) and fallback handling.
   - For TensorRT/edge targets, export with FP16/INT8 calibration (`yolo export model=yolov8n.pt format=onnx imgsz=640 half=True`).
4. **Post-Processing & Coordinate Rescaling**:
   - Apply Non-Maximum Suppression (NMS) with configurable `conf_thres` (e.g. `0.5`) and `iou_thres` (e.g. `0.45`).
   - Invert letterbox padding and scale bounding boxes back to original source resolution.
5. **Resource & Stream Lifecycle**:
   - Always wrap `cv2.VideoCapture` in `try...finally: cap.release()` and validate `ret and frame is not None` before processing.

```python
import cv2
import numpy as np
import onnxruntime as ort

class VisionDetector:
    def __init__(self, onnx_model_path: str, input_size: tuple[int, int] = (640, 640)):
        providers = ['CUDAExecutionProvider', 'CPUExecutionProvider']
        self.session = ort.InferenceSession(onnx_model_path, providers=providers)
        self.input_name = self.session.get_inputs()[0].name
        self.input_size = input_size

    def preprocess(self, frame: np.ndarray) -> np.ndarray:
        if frame is None or frame.size == 0:
            raise ValueError("Empty or corrupt input frame")
        resized = cv2.resize(frame, self.input_size, interpolation=cv2.INTER_LINEAR)
        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        tensor = rgb.astype(np.float32) / 255.0
        return np.expand_dims(np.transpose(tensor, (2, 0, 1)), axis=0)
```

## 4. Efficiency, Effectiveness & Creativity
- **Zero-Copy & Batching**: Batch multi-camera frames into `(B, 3, H, W)` tensors when running on GPU to maximize CUDA occupancy.
- **Threaded Capture**: Decouple `cap.read()` into a dedicated producer thread with a bounded `queue.Queue(maxsize=2)` (dropping stale frames) so inference never stalls on I/O.
- **ROI & Motion Gating**: Run heavy detectors only on cropped Regions of Interest (ROIs) or frames where lightweight frame-differencing exceeds a motion threshold—cutting GPU compute by 3–10× on static cameras.
- **Privacy-by-Design**: For biometric/PII streams (faces, license plates), apply irreversible Gaussian/pixelation blur in-memory before any disk write or network transmission.

## 5. Verification Gates & Quality Standards
- **Preprocess & Shape Gate**:
  ```bash
  python -c "import numpy as np; from detector import VisionDetector; d = VisionDetector('model.onnx'); out = d.preprocess(np.zeros((480, 640, 3), dtype=np.uint8)); assert out.shape == (1, 3, 640, 640); print('PASSED')"
  ```
- **Latency & FPS Benchmark**: Measure P95 per-frame inference time (`time.perf_counter()`) over 100 warmup + 500 timed frames; verify target FPS (e.g., `>= 30 FPS` for real-time).

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Calling `cv2.resize` without `img is not None` check (triggers opaque C++ assertions).
- **Anti-Pattern**: Unbounded frame queues causing OOM under slow inference.
- **Edge Case**: Missing GPU provider in container—catch `ort.OrtException` or check `ort.get_available_providers()` and fall back cleanly to `CPUExecutionProvider`.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Data-Centric Accuracy**: Ten minutes curating hard negatives, lighting shifts, and edge-case labels beats ten hours tweaking hyperparameters.
- **Edge-to-Cloud Deployment**: Export via ONNX/TensorRT with calibrated quantization and profile end-to-end latency (*capture → preprocess → infer → NMS → postprocess*), not just raw model forward pass.
- **Spatial Sanity**: Validate coordinate frames, aspect-ratio letterboxing, and confidence thresholds on real camera noise before trusting automation downstream.
