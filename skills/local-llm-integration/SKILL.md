---
name: local-llm-integration
description: Integrate, serve, and benchmark local open-weight language models using llama.cpp, Ollama, and Apple Silicon MLX. Master GGUF K-quants & dynamic quantization, KV-cache VRAM budgets, speculative decoding, and air-gapped OpenAI-compatible adapters.
---

# Local LLM Integration & Edge Serving

Single-node local LLM performance is governed by one physical bottleneck: **unified-memory / VRAM bandwidth, not FLOPS**. Every decoded token streams the entire active weight footprint plus KV cache from memory—size quantization and context length for `tok/s` headroom first.

## 1. Scope & Routing Boundaries
- **Use for**: Running open-weight models locally or air-gapped via `llama.cpp` (`llama-server`), `Ollama`, Apple Silicon `mlx-lm`, or single-GPU `vLLM`; GGUF K-quant/imatrix selection; VRAM/RAM sizing; speculative decoding; and deterministic OpenAI-compatible adapters.
- **Do NOT use for**: Multi-GPU Kubernetes clusters or disaggregated P/D serving (`ai-inference-infrastructure`), sub-100 KB microcontroller TinyML (`edge-ai-tinyml`), or cloud API orchestration without local hosting.

## 2. Veteran Mental Model: Memory Bandwidth Is the Speed Limit
During interactive decode (`batch_size = 1`), theoretical peak speed is bounded by:
$$\text{Max tok/s} \approx \frac{\text{Memory Bandwidth (GB/s)}}{\text{Active Weights (GB)} + \text{Active KV Cache (GB)}}$$

- An RTX 4090 (~1,008 GB/s) running an 8B `Q4_K_M` model (~5.0 GB) hits ~160+ tok/s; spill just **2 layers** across PCIe 4.0 (~32 GB/s) onto system RAM and speed crashes by 5–10×!
- Sparse MoE models (e.g., 30B total / 3B active parameters) read only the active experts per token, delivering small-model decode speed with large-model knowledge—provided total weights still fit in RAM/VRAM.

## 3. Local Serving & Quantization Workflow

### Step 1: Probe Hardware, Unified Memory & Running Engines
```powershell
nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader 2>$null; if ($LASTEXITCODE -ne 0) { Write-Output "No NVIDIA GPU; inspect CPU/Metal RAM" }
curl.exe -s http://127.0.0.1:11434/api/tags 2>$null | Select-Object -First 20
```

### Step 2: Pick Runtime, GGUF Quant & Context Budget
Consult [references/gguf-quantization-and-vram-sizing.md](references/gguf-quantization-and-vram-sizing.md) before pulling weights:
- **Cross-platform CPU/NVIDIA/AMD**: `llama-server` (`llama.cpp`) or `Ollama` using GGUF `Q4_K_M` / `Q5_K_M` (mixed-precision K-quants) or importance-matrix (`IQ4_XS` / `UD-Q3_K_XL`) when tight on VRAM.
- **Apple Silicon (M1–M4+ Unified Memory)**: `mlx-lm` with native 4-bit/DWQ weights often beats generic GGUF layers by 15–35% sustained `tok/s`.
- **KV-Cache Quantization**: In `llama.cpp` / `Ollama`, enable `q8_0` KV-cache quantization (`-ctk q8_0 -ctv q8_0` or `OLLAMA_KV_CACHE_TYPE=q8_0` + `OLLAMA_FLASH_ATTENTION=1`) to halve long-context RAM overhead with minimal quality loss.

### Step 3: Launch Hardened Endpoint & Deterministic Adapter
See [references/engines-speculative-and-airgap-ops.md](references/engines-speculative-and-airgap-ops.md) for speculative decoding (`--model-draft`), `OLLAMA_KEEP_ALIVE` tuning, and air-gapped firewalling:
```python
from openai import OpenAI
from pydantic import BaseModel

class ExtractedSpec(BaseModel):
    summary: str
    confidence: float

client = OpenAI(base_url="http://127.0.0.1:11434/v1", api_key="local-only")
resp = client.chat.completions.create(
    model="qwen2.5:14b-instruct-q4_K_M",  # Pin exact tag/quant, never bare ":latest"
    messages=[{"role": "user", "content": "Summarize B-tree vs HNSW trade-offs in JSON."}],
    temperature=0.0,
    extra_body={"options": {"num_ctx": 8192}},
    response_format={"type": "json_object"},
)
print(resp.choices[0].message.content)
```

## 4. Failure-Mode Matrix & War Stories

| Failure Mode | Local Symptom | Root Cause | Hard Mitigation |
| :--- | :--- | :--- | :--- |
| **Silent Ollama `num_ctx` Truncation** | RAG answers ignore half the retrieved chunks with no error | Ollama defaults `num_ctx` to 2048/4096 and silently drops earlier tokens | Explicitly pass `num_ctx` >= prompt budget and verify prompt-eval token count |
| **Partial PCIe Layer Spill** | `tok/s` drops from 90 to 4 overnight after context grows | KV cache pushed final layers back to system RAM (`-ngl` partial offload) | Reserve >=1.5 GB VRAM margin; enable Flash Attention + `q8_0` KV cache |
| **Quantization Tool-Call Collapse** | `Q2_K` / `Q3_K_S` emits broken JSON braces & wrong tool args | Aggressive sub-4-bit quant damages structured syntax heads | Stay >= `Q4_K_M` (`Q5_K_M` / `Q6_K` for strict JSON/coding agents); test schema rate |
| **Exposed Localhost Daemon** | Any LAN peer or malicious webpage hits local inference | Ollama/llama-server bound to `0.0.0.0` without auth | Bind strictly to `127.0.0.1` (`OLLAMA_HOST=127.0.0.1:11434`) behind TLS/auth proxy if shared |
| **Cold-Reload Stutter** | Every request stalls 8–15s loading weights from SSD | Default 5-min idle unload (`OLLAMA_KEEP_ALIVE`) evicts model | Set `OLLAMA_KEEP_ALIVE=30m` (or `-1` on dedicated box) and pin model digest |

## 5. Verification Gates & Benchmark Standards
- **Health & Digest Pinning**: `curl -sf http://127.0.0.1:11434/v1/models` returns `200 OK`; model tag + quantization pinned in config (never mutable `:latest`).
- **Real Prompt Benchmark**: Measure cold-load time, **Prompt Eval (`prefill tok/s`)**, **Generation (`decode tok/s >= 20` for interactive UX)**, and **VRAM peak** at actual target `num_ctx` (e.g., 8k/16k), not a 50-token toy prompt.
- **Structured Output Gate**: Assert >=98% valid Pydantic schema parse rate across 20 representative prompts using the chosen quant before shipping locally.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me` (Hardware & Privacy Scoping)**: Ask one question at a time with defaults: (1) *Exact target hardware (VRAM GB, unified RAM GB, Apple Silicon vs NVIDIA vs CPU-only) and minimum interactive `tok/s`?* (2) *Maximum context window (`num_ctx`) needed per request?* (3) *Strict air-gap mandate, or local-first with cloud escalation for hard reasoning?*
- **`/boost` (Deep Reasoning Escalation)**: Engage `/boost` when squeezing 32B–70B models onto tight VRAM envelopes with imatrix dynamic quants, pairing draft/target speculative decoding models, or diagnosing Metal/CUDA kernel crashes.
- **`/learn` (Post-Incident Capture)**: Record verified `tok/s` benchmarks, broken `:latest` tag pulls, and quant-specific JSON failure thresholds for specific hardware SKUs into `learning_proposal.md`.
- **`/automatic-choose-skills` Handoffs**:
  - Scaling to multi-GPU Kubernetes clusters & disaggregated P/D -> `ai-inference-infrastructure`
  - Running local privacy-preserving evals & red-teaming -> `ai-evaluation-safety`
  - Wiring local models into bounded ReAct/LangGraph agents -> `ai-agent-architect`
  - Sub-MB microcontroller / TinyML INT8 deployment -> `edge-ai-tinyml`
  - Packaging local inference sidecars cleanly -> `docker-containerization`
