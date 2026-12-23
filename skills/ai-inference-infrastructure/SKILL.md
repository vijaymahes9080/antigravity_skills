---
name: ai-inference-infrastructure
description: High-throughput low-latency GPU inference serving with vLLM, SGLang, and TensorRT-LLM: disaggregated prefill-decode (P/D), PagedAttention/RadixAttention, FP8/FP4 KV-cache sizing, continuous batching, and Kubernetes latency SLOs.
---

# AI Inference Infrastructure

Engineer GPU serving clusters around the fundamental hardware asymmetry of transformers: **prefill is FLOP-bound, decode is HBM-bandwidth-bound**. Mixing unchunked long prefills with active decode batches destroys tail Inter-Token Latency (ITL).

## 1. Scope & Routing Boundaries
- **Use for**: Production GPU cluster serving (`vLLM`, `SGLang`, `TensorRT-LLM`), disaggregated prefill-decode (P/D) topologies, FP8/FP4/AWQ quantization, KV-cache capacity math, Kubernetes GPU manifests, and TTFT/ITL saturation benchmarking.
- **Do NOT use for**: Single-machine laptop/desktop Ollama, `llama.cpp`, or Apple Silicon MLX setups (`local-llm-integration`), GPU unit-cost FinOps modeling (`finops-cloud-cost-engineering`), or frontend streaming UI (`react-nextjs-pro`).

## 2. Veteran Mental Model: Two Engines Inside One Model
Every token generation request switches physics mid-flight:
1. **Prefill Phase**: Processes $P$ prompt tokens in parallel (`Compute-Bound`). High arithmetic intensity; saturates Tensor Cores. Governs **Time-To-First-Token (TTFT)**.
2. **Decode Phase**: Generates 1 token per step while streaming the entire weight matrix + KV cache from HBM (`Memory-Bandwidth-Bound`). Governs **Inter-Token Latency (ITL / TPOT)** and maximum concurrent batch size.

Co-locating 32k-token prefills onto the same GPU scheduling step as 50 active decode users causes **head-of-line stalls** (ITL jumps from 18 ms to 400 ms). Modern 2026 serving solves this via **chunked prefill** (single-pool) or **disaggregated P/D pools** connected over NVLink/RDMA (NIXL / SGLang bootstrap push).

## 3. Production Sizing & Deployment Workflow

### Step 1: Probe GPU Topology, Interconnect & Driver Stack
```powershell
nvidia-smi --query-gpu=index,name,memory.total,compute_cap,utilization.gpu --format=csv,noheader 2>$null; if ($LASTEXITCODE -ne 0) { Write-Output "No local NVIDIA GPU detected" }
```
Check NVLink / InfiniBand / RoCE fabric (`nvidia-smi topo -m` on Linux) before deciding between Tensor Parallelism (TP inside a fast NVLink domain) vs Pipeline Parallelism or P/D disaggregation across nodes.

### Step 2: Calculate Weights + KV-Cache VRAM & Select Precision
Size KV cache before touching Kubernetes YAML—details and GQA/MLA formulas live in [references/kv-cache-math-and-disaggregated-pd.md](references/kv-cache-math-and-disaggregated-pd.md):
- **Ada (`sm_89`) / Hopper (`sm_90`)**: Use FP8 (`W8A8`) weights + FP8 KV cache (`--kv-cache-dtype fp8`) to halve KV-cache footprint and double cross-node P/D transfer speed with negligible perplexity loss.
- **Blackwell (`sm_100`) & MoE Scale**: Use block-FP8 / MXFP4 kernels (FlashInfer / DeepGEMM) for massive context concurrency.
- **Ampere (`sm_80`)**: Use BF16 or INT4-AWQ/Marlin (no native FP8 Tensor Cores).

### Step 3: Deploy Tuned Production Serving Manifest
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: vllm-qwen-serving
spec:
  replicas: 2
  selector:
    matchLabels: { app: vllm-qwen }
  template:
    metadata:
      labels: { app: vllm-qwen }
    spec:
      containers:
      - name: vllm
        image: vllm/vllm-openai:v0.11.0
        args:
          - "--model=/models/qwen-72b-fp8"
          - "--tensor-parallel-size=4"
          - "--max-model-len=32768"
          - "--gpu-memory-utilization=0.90"
          - "--kv-cache-dtype=fp8"
          - "--enable-chunked-prefill"
          - "--max-num-batched-tokens=8192"
          - "--enable-prefix-caching"
          - "--port=8000"
        resources:
          limits: { nvidia.com/gpu: "4", memory: "192Gi", cpu: "32" }
        volumeMounts:
          - { name: model-weights, mountPath: /models, readOnly: true }
          - { name: dshm, mountPath: /dev/shm }
        startupProbe:
          httpGet: { path: /health, port: 8000 }
          failureThreshold: 36
          periodSeconds: 10
        readinessProbe:
          httpGet: { path: /health, port: 8000 }
          periodSeconds: 5
      volumes:
        - name: model-weights
          persistentVolumeClaim: { claimName: weights-nvme-pvc, readOnly: true }
        - name: dshm
          emptyDir: { medium: Memory, sizeLimit: 16Gi }
```
*(Notice `/dev/shm` sized to `16Gi`—default Kubernetes `64Mi` `/dev/shm` crashes NCCL all-reduce on multi-GPU Tensor Parallelism!)*

### Step 4: Saturation Benchmarking & Autoscaling SLOs
Use [references/slo-benchmarking-and-k8s-tuning.md](references/slo-benchmarking-and-k8s-tuning.md) for `vllm bench serve` / `guidellm` concurrency sweeps, Prometheus metrics (`vllm:num_requests_waiting`, `vllm:gpu_cache_usage_factor`, `vllm:prefix_cache_hits`), and HPA scaling rules.

## 4. Failure-Mode Matrix & War Stories

| Failure Mode | Production Symptom | Root Cause | Hard Mitigation |
| :--- | :--- | :--- | :--- |
| **NCCL `/dev/shm` Crash** | Multi-GPU pod segfaults (`Bus error`) at startup | Kubernetes default `/dev/shm` is 64 MiB | Mount `emptyDir` with `medium: Memory, sizeLimit: 16Gi` |
| **Decode ITL Spikes (400 ms+)** | Streaming stutters whenever one user sends a 50k PDF | Long prefill monopolizes GPU step | Enable `--enable-chunked-prefill` (`max-num-batched-tokens=4096..8192`) or split P/D pools |
| **KV-Cache Preemption Storm** | Throughput collapses by 60% under load | Batch admitted too many long requests; KV blocks swap/recompute | Cap `--max-num-seqs`, enable `--kv-cache-dtype fp8`, scale on `gpu_cache_usage_factor > 0.85` |
| **Cold-Start Pull Timeout** | Autoscaled pod killed by `readinessProbe` before weights load | Pulling 140 GB from HuggingFace Hub on every pod boot | Pre-stage weights on regional NVMe/ReadOnlyMany PVC; add `startupProbe` (6 min+) |
| **FP8/FP4 Reasoning Cliff** | JSON tool calls or math accuracy drops silently after quantizing | Aggressive KV/weight quant on small or reasoning-heavy heads | Validate quantized checkpoint against `ai-evaluation-safety` golden evals before rollout |

## 5. Quantitative Release Gates
- **Tail SLOs at Target Peak RPS**: `P95 TTFT <= 350 ms` (interactive chat), `P95 ITL <= 35 ms` (>28 tok/s per stream), `0` preempted requests under steady-state load.
- **Prefix Cache Hit Rate**: `>= 60%` for agentic/RAG workloads with stable system prefixes (verify via `vllm:prefix_cache_hit_rate` or SGLang RadixAttention metrics).
- **Portability Invariant**: Expose standard OpenAI-compatible `/v1/chat/completions` + `/v1/responses` behind a thin gateway so switching engines (vLLM <-> SGLang <-> TensorRT-LLM) requires zero app changes.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me` (Capacity & Topology Scoping)**: Ask one question at a time with defaults: (1) *What are the hard P95 TTFT and ITL SLOs, and typical prompt-to-output token ratio (e.g., 20:1 RAG vs 1:2 reasoning)?* (2) *Target GPU SKU & interconnect (L4/L40S/H100/H200/B200, NVLink vs PCIe)?* (3) *Do we have shared static prefixes suited for RadixAttention/prefix caching?*
- **`/boost` (Deep Reasoning Escalation)**: Invoke `/boost` when tuning P/D pool ratios (`P:D` replica sizing), debugging cross-node NCCL/NIXL RDMA stalls, or squeezing 1M-context MoE models onto strict VRAM envelopes without violating ITL.
- **`/learn` (Post-Incident Capture)**: Record every OOM kernel incompatibility, `max-num-batched-tokens` cliff, or quantized accuracy regression with exact engine version + GPU `sm_XX` into `learning_proposal.md`.
- **`/automatic-choose-skills` Handoffs**:
  - Single-machine local dev / Ollama / `llama.cpp` / MLX -> `local-llm-integration`
  - Validating quantized model quality/safety regressions -> `ai-evaluation-safety`
  - GPU right-sizing, Spot fallback, and unit-cost modeling -> `finops-cloud-cost-engineering`
  - Alerting, SLO burn rates, and multi-region failover -> `site-reliability-sre`
  - Container image hardening & multi-stage CUDA builds -> `docker-containerization`
