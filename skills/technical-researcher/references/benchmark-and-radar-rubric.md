# Benchmark Normalization & Technology Radar Rubric

Use this reference when comparing competing technologies or issuing Adopt / Trial / Assess / Hold recommendations.

---

## 1. Mandatory Benchmark Disclosure Matrix

Never report a comparative speed, accuracy, or cost number without documenting all seven dimensions:

| Dimension | Required Detail | Example Failure if Omitted |
| :--- | :--- | :--- |
| **Hardware & Topology** | CPU/GPU SKU, RAM/VRAM, NVMe vs network storage, single-node vs cluster | Comparing H100 SXM5 FP8 against L40S FP16 |
| **Software Versions** | Exact runtime, compiler, kernel flags, driver/CUDA version | Citing 2022 Python 3.9 vs 2026 Python 3.13/3.14 numbers |
| **Workload Shape** | Payload size, read/write ratio, selectivity, context length | Microbenchmarking 64-byte keys to predict 50 KB JSONB performance |
| **Concurrency & Warmth** | Client threads, batch size, cold start vs warm page cache | Warm in-memory throughput presented as production p99 |
| **Distribution Metrics** | p50, p95, p99, p99.9 latency + QPS + peak RSS/VRAM | Reporting mean latency while hiding 4-second GC/compaction stalls |
| **Correctness / Quality Gate** | Recall@k, perplexity, error rate under load | Unfairly comparing approximate index (`efSearch=16`) vs exact scan |
| **Measurement Date** | `YYYY-MM-DD` of benchmark run or publication | Stale baseline invalidated by major architectural release |

---

## 2. License Compatibility Quick Matrix

| License Family | Commercial SaaS (Hosted) | Proprietary Binary Distribution | Key Legal/Operational Trap |
| :--- | :--- | :--- | :--- |
| **MIT / BSD-2/3 / Apache-2.0** | Safe | Safe (keep notices; Apache-2.0 adds patent grant) | Minimal friction; verify contributor/patent notices |
| **MPL-2.0** | Safe | Safe (file-level copyleft on modified MPL files) | Keep modified MPL files open-sourced if distributed |
| **GPL-2.0 / GPL-3.0** | Safe if not distributed (watch client JS) | **Viral copyleft** if linked/distributed | Requires legal sign-off before linking into proprietary apps |
| **AGPL-3.0 / SSPL** | **Network-triggered copyleft** | **Viral copyleft** | Exposing over SaaS/API can trigger full source disclosure |
| **BSL / Elastic / Source-Available** | Restricted (often forbids competing managed service) | Restricted | Time-delayed OSS conversion; verify hosted-service clauses |

---

## 3. Technology Radar Decision Rubric

| Ring | Evidence Threshold | Operational Action |
| :--- | :--- | :--- |
| **Adopt** | >= 2 independent production case studies, stable v1+/LTS API, clean security/license profile, clear rollback path | Safe default for new production workloads |
| **Trial** | Proven in benchmarks and pilot deployments; minor operational rough edges or evolving ecosystem | Approve for bounded non-critical services or shadow traffic |
| **Assess** | Promising paper/release (< 12 months), unverified tail-latency or scale behavior | Timebox a 1–2 week spike/prototype; block production dependency |
| **Hold** | Deprecated upstream, critical unpatched security/maintenance decay, or severe TCO/lock-in regression | Freeze new adoption; plan migration path |
