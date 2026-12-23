---
name: ai-inference-infrastructure
description: High-throughput low-latency GPU inference serving, continuous batching, PagedAttention, KV-cache optimization, TensorRT-LLM, vLLM cluster deployment, quantization (FP8/AWQ), and inference latency SLOs.
---

# Master AI Inference Infrastructure & High-Performance Serving

## 1. Intended Role & Domain
- **Primary Domain**: AI Infrastructure, GPU Serving & Latency Optimization
- **Target Roles**: AI Infrastructure Engineer, ML Systems Architect, Inference Specialist
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"gpu inference"`, `"vllm deployment"`, `"tensorrt-llm"`, `"kv cache optimization"`, `"continuous batching"`, `"pagedattention"`, `"inference latency slo"`, `"fp8 quantization"`, `"awq inference"`, `"model serving cluster"`.
- **Contextual Inferences**: Deploying production LLM backends on Kubernetes/bare-metal, optimizing TTFT (<200ms) and ITL (<20ms), or sizing multi-GPU tensor parallelism.
- **Explicit Exclusions**:
  - Lightweight local CPU/dev inference -> use `local-llm-integration`.
  - Frontend chat UI -> use `react-nextjs-pro`.

## 3. Real-Time Execution & Research Workflow
1. **Inspect Existing Inference Configs & Hardware**:
   ```bash
   nvidia-smi --query-gpu=name,memory.total,compute_cap --format=csv,noheader 2>/dev/null || echo "No local GPU"
   find . -maxdepth 4 \( -name "*vllm*" -o -name "*tensorrt*" -o -name "*inference*.py" \) 2>/dev/null
   ```
2. **Select Precision & Size KV-Cache**:
   - Choose FP16/BF16, FP8 (W8A8 on `sm_89`/`sm_90`), or INT4-AWQ.
   - Formula: `KV_Cache = 2 * n_layers * n_heads * head_dim * bytes * max_seq_len * batch_size`.
3. **Configure Parallelism & Chunked Prefill**:
   - Set `--tensor-parallel-size N` to match single-node GPU count; enable `--enable-chunked-prefill` so long prompts don't starve active token generation.
4. **Deploy Production Manifest (`vllm-deployment.yaml`)**:
   ```yaml
   apiVersion: apps/v1
   kind: Deployment
   metadata:
     name: vllm-llama3-serving
   spec:
     replicas: 2
     selector:
       matchLabels: { app: vllm-llama3 }
     template:
       metadata:
         labels: { app: vllm-llama3 }
       spec:
         containers:
         - name: vllm-server
           image: vllm/vllm-openai:v0.6.3
           args: ["--model", "meta-llama/Meta-Llama-3.1-70B-Instruct", "--tensor-parallel-size", "4", "--max-model-len", "8192", "--gpu-memory-utilization", "0.92", "--enable-chunked-prefill", "--port", "8000"]
           resources:
             limits: { nvidia.com/gpu: "4", memory: "128Gi", cpu: "16" }
           readinessProbe:
             httpGet: { path: /health, port: 8000 }
             initialDelaySeconds: 60
   ```
5. **Instrument Prometheus SLOs**:
   - Scrape `vllm:num_requests_waiting`, `vllm:gpu_cache_usage_factor`, and `vllm:time_to_first_token_seconds`.

## 4. Efficiency, Effectiveness & Creativity
- **PagedAttention Tuning**: Set `--gpu-memory-utilization 0.90–0.92` to maximize KV-cache blocks without OOMing.
- **mTLS & Read-Only Weights**: Mount model weights from a read-only PVC and gate `/v1/chat/completions` behind API tokens or mTLS.
- **Live Engine & Flag Check**: Use `search_web` to verify latest vLLM / TensorRT-LLM flags and supported quantization kernels (`fp8`, `awq`, `marlin`) for the target GPU architecture (`sm_89`, `sm_90`) before generating manifests.

## 5. Verification Gates & Quality Standards
- `/health` readiness probe returns `200 OK`; `/v1/chat/completions` verified under concurrent load.
- P95 TTFT < 250ms and GPU utilization > 80% under target concurrency.

## 6. Anti-Patterns & Edge Cases
- **CUDA OOM During Prefill**: Lower `--max-num-batched-tokens` and reduce `--gpu-memory-utilization` to `0.88`.
- **KV-Cache Exhaustion**: Alert on `vllm:num_requests_waiting > 0` and autoscale replicas via HPA.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Throughput–Latency Pareto Tuning**: Balance `TTFT` vs. `ITL` intentionally using continuous batching, prefix/KV-cache reuse, speculative decoding, and precision-aware quantization (`FP8`/`AWQ`/`INT4`) validated against task evals.
- **Capacity Safety**: Always size for bursty tail traffic, expose GPU utilization + KV-cache saturation metrics, and autoscale with warm pools to avoid cold-start cliffs.
- **Portability**: Keep serving APIs OpenAI/standard-compatible behind a thin router so hardware or engine migrations (vLLM, TensorRT-LLM, SGLang) require zero app rewrites.
