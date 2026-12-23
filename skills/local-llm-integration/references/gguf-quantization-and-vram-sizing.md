# GGUF Quantization & VRAM / Unified-Memory Sizing

Fit the model, the *full* target context KV cache, and CUDA/Metal scratch buffers comfortably inside GPU VRAM or Apple Silicon wired memory—crossing onto PCIe system RAM destroys decode throughput.

## 1. Quantization Tier Guide (2026 Practice)

| Quantization | Bits/Weight | Quality Retention | Best Use Case |
| :--- | :--- | :--- | :--- |
| **`Q8_0` / `FP8`** | ~8.5 / 8.0 | Near-lossless reference | Benchmarking, delicate code/math evals when VRAM is abundant |
| **`Q6_K`** | ~6.56 | Virtually indistinguishable from FP16 | High-stakes tool calling and structured JSON on 8B–32B models |
| **`Q5_K_M`** | ~5.69 | Minimal perplexity drift | Sweet spot for coding assistants when `Q4_K_M` shows syntax slips |
| **`Q4_K_M`** | ~4.85 | Best speed-to-intelligence baseline | Default production choice for 7B–70B GGUF models |
| **`IQ4_XS` / `UD-Q3_K_XL`** | ~4.25 / ~3.4 | Importance-matrix / dynamic layer bits | Squeezing 32B/70B models onto 16–24 GB cards (prefer over naive `Q3_K_S`) |
| **`MLX 4-bit / DWQ`** | ~4.0–4.5 | Optimized Metal / Dynamic Weight Quant | Apple Silicon (`mlx-lm`) peak unified-memory throughput |

*(Avoid uniform `Q2_K` or naive `Q3_K_S` for multi-step agents—attention drift breaks tool schemas.)*

## 2. Realistic Footprint Table (Weights + 8k Context KV Cache + Overhead)

| Model Size | `Q4_K_M` Weights | + 8k KV (`fp16` vs `q8_0`) | Safe Minimum VRAM / Unified RAM |
| :--- | :--- | :--- | :--- |
| **8B (GQA-8)** | ~4.9 GB | +1.1 GB / +0.6 GB | **8 GB** GPU (or 16 GB Mac) |
| **14B** | ~8.8 GB | +1.6 GB / +0.9 GB | **12–16 GB** GPU (24 GB Mac) |
| **32B** | ~19.5 GB | +2.6 GB / +1.4 GB | **24 GB** GPU (with `q8_0` KV) or 36 GB Mac |
| **70B (GQA-8)** | ~42.5 GB | +3.0 GB / +1.6 GB | **48 GB+** (dual 24 GB / 64 GB+ Mac) |

### Apple Silicon Wired Memory Tip
On macOS, Metal caps GPU-allocatable wired memory around ~66–75% of physical RAM by default. Never target a 30 GB model on a 32 GB MacBook without leaving OS headroom—swap thrashing stalls the entire desktop.

## 3. Enabling KV-Cache Quantization Safely
- **llama.cpp (`llama-server`)**:
  ```bash
  llama-server -m ./models/qwen2.5-14b-instruct-q4_k_m.gguf \
    -ngl 99 -c 16384 -fa on -ctk q8_0 -ctv q8_0 --host 127.0.0.1 --port 8080
  ```
- **Ollama**: Set `OLLAMA_FLASH_ATTENTION=1` and `OLLAMA_KV_CACHE_TYPE=q8_0` in daemon environment variables before starting `ollama serve`.
*(Always re-check long-context needle retrieval after enabling `q4_0` KV cache; `q8_0` is the safe default.)*
