# SLO Benchmarking, Prometheus Metrics & Kubernetes Tuning

Never deploy an inference cluster using peak `tokens/sec` from a single synthetic prompt; measure **goodput**—the maximum RPS that satisfies both P95 TTFT and P95 ITL simultaneously.

## 1. Saturation Benchmark Sweep (`vllm bench serve` / `guidellm`)
Run Poisson arrival sweeps across increasing request rates (`--request-rate 1, 2, 4, 8, 16`) using realistic input/output length distributions (never uniform 100/100 tokens):
```bash
vllm bench serve \
  --backend openai-chat \
  --base-url http://localhost:8000 \
  --model /models/qwen-72b-fp8 \
  --dataset-name sharegpt \
  --dataset-path ./prod_sample_prompts.json \
  --num-prompts 500 \
  --request-rate 8 \
  --percentile-metrics ttft,tpot,itl \
  --metric-percentiles 50,95,99
```
Plot `Concurrency / RPS` vs `P95 TTFT` and `P95 ITL`. The knee where `P95 ITL` bends upward marks your true per-replica saturation ceiling—set autoscaling targets at **70–75% of that knee** so traffic spikes do not trigger queuing cascades.

## 2. Critical Prometheus Alerting Signals
Scrape `/metrics` from every serving pod and alert on early saturation indicators *before* HTTP 504s occur:

| Metric (`vLLM`) | Healthy Steady State | Warning / Scale Trigger | Meaning |
| :--- | :--- | :--- | :--- |
| `vllm:num_requests_waiting` | `0` | `> 2` sustained 30s | Requests queued behind full KV/batch slots |
| `vllm:gpu_cache_usage_factor` | `0.30 – 0.75` | `> 0.85` sustained 60s | Imminent KV-cache exhaustion & preemption |
| `vllm:num_preemptions_total` | `0` | Rate `> 0/min` | Active requests evicted & recomputed (wasted FLOPs!) |
| `vllm:time_to_first_token_seconds` | P95 `< 0.35s` | P95 `> 0.60s` | Prefill pool saturated or prefix cache misses |
| `vllm:inter_token_latency_seconds` | P95 `< 0.035s` | P95 `> 0.060s` | Prefill interference or excessive decode batch size |

## 3. Kubernetes Production Hardening Checklist
- **Weight Staging**: Store Safetensors/FP8 shards on fast regional NVMe/FSx/GCS-FUSE with local node cache or `ReadOnlyMany` PVC; never download multi-GB weights over public internet inside pod `entrypoint`.
- **NUMA & PCIe Pinning**: Ensure Kubernetes GPU device plugin + topology manager (`single-numa-node` policy) align CPU workers and NIC/RDMA interfaces to the same NUMA socket as the allocated GPUs.
- **Graceful Draining**: Configure `terminationGracePeriodSeconds: 120` and a `preStop` hook so in-flight streaming SSE responses finish cleanly during rolling updates instead of dropping user streams mid-sentence.
- **Warm Pool / Scale-to-Zero Caution**: Keep >=1 warm replica per latency-critical tier; cold-booting a 70B+ model (pod schedule + container pull + weight load + CUDA graph capture) takes 90–240 seconds.
