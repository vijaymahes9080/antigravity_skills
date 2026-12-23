# Camera Calibration, Color Hygiene & Evaluation Loops

## 1. Color Space & Quantization Pitfalls

- **BT.601 vs BT.709 & Limited vs Full Range**: Hardware H.264/HEVC decoders often emit YUV in BT.709 limited range (`Y: 16..235`, `UV: 16..240`). Converting with a BT.601 full-range matrix clips shadows/highlights and shifts skin/metal hues—always inspect `AVColorSpace` / `AVColorRange` metadata from PyAV/FFmpeg or GStreamer caps.
- **INT8 Calibration Data Rules**: TensorRT/ORT INT8 PTQ calibration requires 200–500 *representative* frames covering night/day glare, motion blur, rain, and edge angles. Calibrating on clean studio frames clips dynamic range on outdoor highlights and silently collapses recall. Keep NMS, box-decoding heads, and sigmoid layers in FP16/FP32.

## 2. Intrinsics, Extrinsics & Coordinate Sanity

Never feed raw distorted pixel coordinates into distance estimation or robotic grasp planning:

1. **Intrinsics (`K`, `distCoeffs`)**: Calibrate with ChArUco boards covering image corners (radial distortion `k1, k2, k3` peaks at edges) until RMS reprojection error `< 0.35 px`.
2. **Undistortion Caching**: Precompute `cv2.initUndistortRectifyMap()` once at startup and apply `cv2.remap()` per frame (or fuse into your CUDA preprocess kernel) instead of calling `cv2.undistort()` every frame.
3. **Planar Homography vs PnP**: Use `cv2.findHomography(..., cv2.RANSAC)` only when targets lie strictly on a flat plane (conveyor belt, floor); use `cv2.solvePnP` with known 3D object CAD keypoints for elevated 3D objects.
4. **Coordinate Inversion Test**: Every letterbox function must pair with an exact inverse function tested against round-trip assertions:

```python
def unscale_boxes(
    boxes_xyxy: np.ndarray, scale: float, pad_xy: tuple[int, int], src_hw: tuple[int, int]
) -> np.ndarray:
    pad_x, pad_y = pad_xy
    src_h, src_w = src_hw
    out = boxes_xyxy.copy().astype(np.float32)
    out[:, [0, 2]] = np.clip((out[:, [0, 2]] - pad_x) / scale, 0, src_w)
    out[:, [1, 3]] = np.clip((out[:, [1, 3]] - pad_y) / scale, 0, src_h)
    return out
```

## 3. Data-Centric Evaluation Beyond Aggregate mAP

Aggregate `mAP@50:95` masks catastrophic blind spots. Slice validation metrics across:
- **Object Pixel Area**: Small (`< 32^2 px`), medium (`32^2..96^2 px`), large (`> 96^2 px`). Small-object drops indicate excessive input downscaling or aggressive letterbox stride loss.
- **Environmental Slices**: Low-light, backlit glare, motion blur, partial occlusion, and camera-angle subsets.
- **Confidence Calibration**: Plot reliability diagrams (expected vs observed precision per confidence bin) before picking a production `conf_thres`; uncalibrated models trigger alert fatigue under threshold drift.
- **Hard-Negative Feedback Loop**: Log low-confidence (`0.25..0.55`) crops and human-overridden false positives, deduplicate with perceptual hashes or embedding similarity, and prioritize them in the next labeling batch—10 minutes curating hard negatives outperforms days of hyperparameter sweeps.
