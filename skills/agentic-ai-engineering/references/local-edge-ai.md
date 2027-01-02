# Local AI & Edge Agent Engineering

Design resource-aware agents for laptops, desktops, workstations, and edge hardware without overpromising large-cloud-model equivalence.

## 1. Hardware-First Sizing Checklist

Before recommending a local model, check actual:
- **Available RAM / VRAM** (leave OS + KV-cache headroom; model weights ≠ total memory!)
- **Compute backend** (CUDA, Metal/MPS, ROCm, Vulkan, CPU AVX/NEON)
- **Storage & bandwidth** (disk footprint, load/unload time)
- **Latency & battery/thermal targets** (TTFT, tokens/sec, energy budget)

## 2. Quantization & Runtime Stack

- **Runtimes**: `llama.cpp` (portable C/C++ GGUF), **Ollama** (convenient local service), **MLX** (Apple Silicon unified memory), **vLLM / SGLang** (dedicated GPU serving).
- **Quantization**: GGUF K-quants (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`) reduce memory dramatically with task-dependent quality tradeoffs — benchmark on your actual tool-calling/JSON tasks.
- **Small Language Model (SLM) Agent Design**:
  - Narrow tool lists (2–5 crisp tools beat 30 verbose schemas).
  - Strict grammar/JSON-schema constrained decoding where supported.
  - Offload math, sorting, parsing, and validation to deterministic tools.
  - Keep context budgets tight (`4K–16K` active window for speed and quality).
  - Pair with local offline indexes (SQLite FTS5 / lightweight FAISS).

## 3. Hybrid Local-Cloud Routing

- Keep private/sensitive/simple deterministic tasks **local** (`EDGE`).
- Route genuinely complex reasoning or long-context synthesis to **cloud** only when authorized and privacy policy permits.
- Always measure peak RAM, TTFT, throughput, storage, and task pass rate — never claim parity without benchmarks.
