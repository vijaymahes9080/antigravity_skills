# Local Engines, Speculative Decoding & Air-Gapped Operations

Choose the simplest runtime that satisfies your hardware, latency, and concurrency constraints.

## 1. Local Engine Decision Matrix

| Engine | Primary Hardware | Concurrency / Batching | When to Pick |
| :--- | :--- | :--- | :--- |
| **Ollama** | Cross-platform (CUDA/Metal/CPU) | Single-user -> light parallel (`OLLAMA_NUM_PARALLEL`) | Fastest team onboarding, Modelfile packaging, simple REST/OpenAI local sidecar |
| **`llama-server` (`llama.cpp`)** | Cross-platform (CUDA/Vulkan/Metal/CPU) | Continuous batching + slots (`-np`) | Fine-grained control over `-ngl`, `-ctk/-ctv`, grammar-constrained GBNF JSON, and draft models |
| **`mlx-lm` (`mlx_lm.server`)** | Apple Silicon M1–M4+ | Low-concurrency local dev | Maximum `tok/s` on macOS unified memory + native Metal speculative decoding |
| **Single-GPU `vLLM`** | NVIDIA Linux/WSL2 (>=16 GB) | High continuous batching (`10+` concurrent users) | When a local box serves an internal team or CI runner concurrently |

## 2. Speculative Decoding & Native MTP Speedups
Speculative decoding pairs a tiny draft model (0.5B–1.5B from the *same tokenizer family*) or native Multi-Token Prediction (MTP) heads with a large target model, verifying multiple draft tokens in one target forward pass without altering output distribution:
- Expect **1.5×–2.1×** decode speedups on repetitive structured payloads (JSON schemas, TypeScript/Python boilerplate, SQL).
- **`llama-server` Draft Setup**:
  ```bash
  llama-server \
    -m ./models/qwen2.5-32b-instruct-q4_k_m.gguf \
    -md ./models/qwen2.5-0.5b-instruct-q8_0.gguf \
    -ngl 99 -ngld 99 --draft-max 8 --host 127.0.0.1 --port 8080
  ```
- **Rule of Thumb**: Draft and target models *must* share the exact same vocabulary/tokenizer. Verify acceptance rate (`> 55%`); on open-ended creative prose, speculative overhead can break even.

## 3. Air-Gapped & Privacy-Hardened Operations
1. **Checksum Verification**: Verify SHA-256 digests of `.gguf` / `.safetensors` files before moving them onto air-gapped networks; avoid untrusted `pickle` (`.bin`/`.pt`) checkpoints (`Safetensors` or `GGUF` only).
2. **Offline Tokenizer/Hub Isolation**: Set `HF_HUB_OFFLINE=1` and `TRANSFORMERS_OFFLINE=1` in air-gapped containers so libraries fail fast instead of hanging on DNS timeouts.
3. **Network Binding**: Bind local servers to `127.0.0.1`; if shared across a LAN, front with Nginx/Caddy TLS + bearer token auth and disable unauthenticated `/api/pull` or model-management endpoints.
4. **Local-First Hybrid Escalation**: Route PII scrubbing, embeddings, and 80% of routine classification/drafting locally; escalate only anonymized, hard multi-step reasoning prompts to frontier cloud APIs when policy permits.
