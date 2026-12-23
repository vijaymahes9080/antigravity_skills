---
name: local-llm-integration
description: Integrate, serve, and benchmark local open-weight language models using Ollama, vLLM, and llama.cpp. Master GGUF quantization, hardware acceleration, streaming responses, and OpenAI-compatible API adapters.
---

# Master Local LLM Integration & Self-Hosted Inference

## 1. Intended Role & Domain
- **Primary Domain**: Artificial Intelligence & Self-Hosted Inference Infrastructure
- **Target Roles**: Local LLM Integration Engineer, Edge AI Engineer, AI Infrastructure Specialist
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"local llm"`, `"ollama"`, `"vllm"`, `"llama.cpp"`, `"gguf quantization"`, `"offline ai model"`, `"run mistral locally"`, `"run llama 3 locally"`.
- **Contextual Inferences**: Air-gapped environments, zero-cloud data privacy mandates, or cost-constrained offline inference.
- **Chained Predecessors**: `ai-agent-architect`, `ai-rag-retrieval-engineering`.
- **Explicit Exclusions**:
  - Tasks strictly requiring managed proprietary cloud APIs (OpenAI, Gemini, Anthropic) with no local hosting.
  - Host devices with `< 4GB` available RAM/VRAM unable to load minimal quantized models.

## 3. Real-Time Execution & Research Workflow
1. **Live Model/Engine Docs & Hardware Inspection**:
   - Use `search_web` to check latest Ollama model tags, vLLM flags, or `llama.cpp` GGUF quantization benchmarks for the target GPU.
   ```bash
   nvidia-smi 2>/dev/null || echo "No NVIDIA GPU; checking CPU/Metal"
   curl -s http://localhost:11434/api/tags || echo "Ollama not running"
   ```
2. **VRAM & Quantization Sizing**:
   - Estimate footprint: `Memory (GB) ≈ Params (B) * Bits_per_weight / 8 * 1.2` (includes KV cache).
   - Choose `Q4_K_M` for balanced quality/speed, `Q8_0` for near-lossless precision.
3. **Local Engine Launch**:
   - Ollama: `ollama run llama3.1:8b`
   - vLLM: `vllm serve meta-llama/Llama-3.1-8B-Instruct --gpu-memory-utilization 0.9`
4. **OpenAI-Compatible Client Adapter**:
   - Point client to `http://localhost:11434/v1` (Ollama) or `http://localhost:8000/v1` (vLLM) with `stream=True` for SSE streaming and `response_format={"type": "json_object"}` when structured output is required.

```python
from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
stream = client.chat.completions.create(
    model="llama3.1:8b",
    messages=[{"role": "user", "content": "Explain vector indexing concisely."}],
    temperature=0.2,
    stream=True,
)
for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## 4. Efficiency, Effectiveness & Creativity
- **Keep-Alive Tuning**: Configure `OLLAMA_KEEP_ALIVE` so frequently called models stay resident in VRAM instead of reloading on every request.
- **Speculative Decoding / Draft Models**: Pair a small draft model with a larger target model in `llama.cpp`/vLLM to accelerate token generation 1.5–2.5× without changing output distribution.
- **Air-Gapped Security**: Bind local servers to `127.0.0.1` unless fronted by an authenticated reverse proxy.

## 5. Verification Gates & Quality Standards
- **Endpoint Health Gate**:
  ```bash
  curl -sf http://localhost:11434/v1/models
  ```
- **Latency & Throughput Gate**: Measure Time-To-First-Token (TTFT) and Tokens/sec (`tok/s`) across 5–10 prompts to confirm interactive responsiveness.

## 6. Anti-Patterns & Edge Cases
- **Anti-Pattern**: Pulling multi-gigabyte models without checking disk space and VRAM budget first.
- **Edge Case**: CUDA OOM—reduce context length (`num_ctx 2048`), drop quantization (e.g. `Q8_0` → `Q4_K_M`), or offload fewer layers (`--n-gpu-layers`).

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Hardware-First Model Selection**: Match quantized parameter size (`GGUF Q4_K_M`/`Q6_K`, `AWQ`, `FP8`) to real VRAM/unified-memory bandwidth first—tokens/sec beats theoretical benchmark scores on the edge.
- **Local-Cloud Hybrid Routing**: Run fast private drafts, embeddings, and sensitive PII work locally via Ollama/`llama.cpp`/vLLM, escalating only hard reasoning turns to frontier APIs.
- **Reproducible Adapters**: Pin model digests, context lengths, temperature, and OpenAI-compatible wrappers so local dev and offline CI behave deterministically.
