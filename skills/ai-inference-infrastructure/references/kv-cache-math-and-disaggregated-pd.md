# KV-Cache Math & Disaggregated Prefill-Decode (P/D)

Sizing KV cache inaccurately is the #1 cause of Kubernetes GPU OOMs and sudden throughput collapse under concurrent users.

## 1. Exact KV-Cache Memory Formula
For standard Grouped-Query Attention (GQA) or Multi-Head Attention (MHA):
$$\text{KV}_{\text{bytes/token}} = 2 \times n_{\text{layers}} \times n_{\text{kv\_heads}} \times d_{\text{head}} \times \text{bytes\_per\_elem}$$

- Notice **`n_kv_heads`**, *not* `n_heads`! GQA (e.g., 8 KV heads vs 64 query heads) shrinks KV cache by 8×.
- Models using **Multi-head Latent Attention (MLA)** (e.g., DeepSeek-V3/R1 family) compress KV states into a low-rank latent vector (~576 dims total per token), reducing KV footprint by ~10–15× compared to classic MHA.

### Quick Reference (Llama-3.1-70B Instruct: 80 layers, 8 KV heads, 128 head_dim)
- **BF16 (2 bytes)**: `2 * 80 * 8 * 128 * 2` = **327,680 bytes/token (~320 KB/token)** -> 32k context = **10.0 GB per concurrent request**!
- **FP8 (1 byte)**: **~160 KB/token** -> 32k context = **5.0 GB per concurrent request** (2× concurrency for free).
- **FP4 / MXFP4 (0.5 byte + block scale)**: **~85 KB/token** -> 32k context = **~2.7 GB per concurrent request**.

### Total GPU Allocation Rule
1. Compute weight footprint: `Params_B * (bits / 8)`.
2. Divide across TP rank: `Weights_per_GPU = Total_Weights / TP`.
3. Reserve `~1.5–3 GB` per GPU for CUDA context, PyTorch activations, and CUDA graphs.
4. Remaining VRAM * `gpu_memory_utilization` = **KV-Cache Pool**. Divide by `KV_bytes_per_token * avg_active_seq_len` to find true max concurrency!

## 2. Disaggregated Prefill-Decode (P/D) Architecture
When prompt lengths exceed ~8k tokens or workloads mix batch summarization with interactive chat, split the cluster into dedicated pools:

| Engine | P/D Mechanism | Key Strengths & Config Notes |
| :--- | :--- | :--- |
| **vLLM** | `NixlConnector` / `LMCacheConnectorV1` | Async RDMA KV send/recv via NVIDIA NIXL; supports KV offloading to CPU DRAM / NVMe for multi-turn agent caches |
| **SGLang** | Bootstrap rendezvous + RDMA push | Tightly coupled with **RadixAttention**; decode nodes reuse shared radix prefixes and fetch only delta KV blocks from prefill nodes |
| **TensorRT-LLM** | Disaggregated Executor + UCX/NIXL | Highest raw kernel efficiency on Hopper/Blackwell (`FP8`/`NVFP4`) once TensorRT engine build pipeline is automated |

### Sizing the P:D Ratio
- Measure average `prefill_time` vs `decode_time` per request on your real traffic distribution.
- **RAG / Agentic (20k input, 300 output)**: Prefill-heavy -> start with `2P : 1D` or `3P : 1D`.
- **Reasoning / Coding (2k input, 4k output)**: Decode-heavy -> start with `1P : 2D` or `1P : 3D`, scaling D-nodes independently on memory bandwidth & KV capacity.

## 3. Prefix / Radix Caching Invariants
- Never place dynamic timestamps, random request IDs, or per-user greetings *before* shared system prompts and tool schemas; a single changed token at index 5 invalidates the entire prefix KV cache!
- Route repeat-user or multi-turn agent requests via **prefix-aware / session-affinity load balancing** (consistent hash on first 512 tokens or `session_id`) so requests hit warm GPU KV blocks instead of cold replicas.
