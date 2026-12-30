---
name: model-architecture-design
description: Design, size, and evaluate neural network and foundation model architectures (Transformers, MoE, SSM/Hybrid, Vision/Multimodal) with FLOPs/VRAM/KV-cache budgeting, inductive-bias selection, scaling laws, and quantization-aware design.
---

# Model Architecture Design & Compute-Optimal Sizing

## 1. Core Mental Model: Capacity-vs-Envelope Co-Design
A model architecture is only valid inside its **hardware, latency, and data-regime envelope**. Never pick a backbone from hype alone—co-design **inductive bias**, **parameter/active-FLOPs budget**, **KV-cache/activation memory**, and **target precision (BF16/FP8/INT4)** from day one.

## 2. Activation Boundaries & `/automatic-choose-skills` Handoffs
- **Activate For**: Designing custom neural architectures, selecting or adapting foundation model backbones (Dense vs. MoE vs. SSM/Hybrid), sizing context/KV-cache/VRAM budgets, designing multimodal fusion/adapters, and planning architecture ablations.
- **Handoffs**:
  - Serving/vLLM/SGLang/TensorRT-LLM deployment -> `ai-inference-infrastructure`
  - Local GGUF/Ollama/MLX quantization & serving -> `local-llm-integration`
  - Microcontroller/NPU INT8/INT4 deployment -> `edge-ai-tinyml`
  - OpenCV/YOLO/SAM2 vision pipelines -> `computer-vision-engineer`
  - Eval harnesses, red-teaming & safety gates -> `ai-evaluation-safety`

## 3. Five-Phase Model Architecture Design Pipeline
1. **Constraint & Data-Regime Framing**: Lock target task, context length, p99 latency/TTFT/TPOT SLOs, training/inference hardware (VRAM, memory bandwidth, interconnects), and dataset token/sample count (Chinchilla-optimal vs. inference-optimal overtraining).
2. **Backbone & Inductive-Bias Selection**: Choose the minimal architecture family that matches data structure and compute budget (see Matrix below).
3. **FLOPs, Activation & KV-Cache Budgeting**:
   - Compute active FLOPs/token ($2 \times N_{\text{active}}$ for dense/MoE forward pass) and check arithmetic intensity against GPU/NPU Roofline limits.
   - Budget KV-cache memory: $2 \times L \times n_{\text{kv\_heads}} \times d_{\text{head}} \times S \times B \times \text{bytes}$; apply GQA/MQA, MLA, or sliding-window/hybrid attention when context $S$ dominates VRAM.
4. **Loss, Stability & Quantization-Aware Design**: Specify normalization (RMSNorm/Pre-LN), positional encoding (RoPE/YaRN/ALiBi), activation (SwiGLU), router load-balancing (for MoE), and QAT/outlier-suppression if targeting FP8/INT4.
5. **Ablation & Scaling Verification**: Validate on a small proxy scale (e.g., 100M–1B) with matched token budgets before scaling; verify gradient norms, loss curves, and downstream capability-shape metrics.

## 4. Architecture Selection Matrix

| Workload / Regime | Recommended Architecture | Key Design Lever | Trap to Avoid |
| :--- | :--- | :--- | :--- |
| **General Reasoning / Long-Form** | **Dense Transformer (GQA + RoPE + SwiGLU)** | GQA ratio & context scaling (YaRN) | Unbounded MHA KV-cache blowing VRAM at long context |
| **High-Capacity, Low-FLOPs Inference** | **Sparse MoE (Top-k + Shared Experts)** | Active-to-total param ratio & aux-loss-free routing | Router collapse or all-to-all communication bottlenecks |
| **Ultra-Long Sequence / Streaming** | **Hybrid SSM + Attention (e.g., Mamba-2 + GQA)** | Interleaved attention layers for exact recall | Pure SSM failing needle-in-a-haystack associative recall |
| **Spatial / Real-Time Vision** | **ViT / ConvNeXt / Hierarchical Backbone** | Patch size, window attention, FPN multi-scale | Quadratic global attention on high-res inputs |
| **Multimodal (Vision/Audio + LLM)** | **Frozen/Adapted Encoder + Projector + LLM** | Token-merging /resampler (Perceiver/C-Abstractor) | Flooding LLM context with thousands of raw patch tokens |

## 5. Production Failure Modes
1. **Memory-Bandwidth Starvation**: Designing a wide-but-shallow model or huge batch-1 dense model that is memory-bandwidth bound during decode instead of compute-bound.
2. **MoE Router Collapse**: Imbalanced expert utilization starving capacity or causing dropped tokens under fixed capacity factors.
3. **Train-Inference Precision Mismatch**: Training in BF16 with extreme activation outliers that collapse when quantized to INT4/FP8 post-training.

## 6. Open-Source Reference Architectures
- **Distributed Training & Parallelism**: `NVIDIA/Megatron-LM` (Tensor, Pipeline, Sequence, Context Parallelism, and MoE routing).
- **MLA & Fine-Grained MoE**: `deepseek-ai/DeepSeek-V3` (Multi-head Latent Attention low-rank KV compression + aux-loss-free DeepSeekMoE).
- **State Space Models & Hybrids**: `state-spaces/mamba` (Mamba / Mamba-2 $O(1)$ inference memory + hybrid GQA interleaving).
- **Serving & Kernel Mapping**: `vllm-project/vllm` and `sgl-project/sglang` (PagedAttention, FP8/INT4 KV-cache quantization, Triton/FlashInfer kernels).

## 7. Verification Gate
- Every proposed architecture includes: (1) **Parameter & Active-FLOPs breakdown** (training $\approx 6 \times N_{\text{active}} \times D$, decode $\approx 2 \times N_{\text{active}}$), (2) **VRAM & KV-cache budget** at target batch/context, (3) **Ablation plan** with baseline comparison, and (4) **Target precision & serving handoff**.
