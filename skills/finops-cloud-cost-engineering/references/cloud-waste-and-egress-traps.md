# Cloud Waste, Egress & Commitment Traps

## 1. The Hidden Networking & Egress Tax

Cloud bills frequently hide 15–35% of spend under `Data Transfer` and `NAT Gateway`:

| Anti-Pattern | Why It Burns Cash | Deterministic Fix |
| :--- | :--- | :--- |
| **Private subnet -> NAT Gateway -> S3/GCS/DynamoDB** | Pays `$0.045/GB` NAT processing fee on every byte read/written to object storage. | Provision free **VPC Gateway Endpoints** (AWS) or **Private Google Access** (GCP). |
| **Chatty microservices across Availability Zones** | Pays `$0.01/GB` each direction (`$0.02/GB` round-trip) for Kafka, Redis, or gRPC chatter. | Enable Kubernetes **Topology Aware Hints** (`topology.kubernetes.io/zone`) and AZ-local read replicas. |
| **Pulling multi-GB ML/Docker images on Spot churn** | Every autoscaled node re-downloads 8 GB CUDA layers across NAT or internet. | Host regional pull-through registry caches (`ECR` pull-through / Harbor) + slim distroless images. |
| **Unbounded CloudWatch / Stackdriver ingestion** | Debug-level JSON logs cost `$0.50+/GB` ingested plus retention. | Drop `DEBUG` at FluentBit/OTel collector edge; route bulk audit logs directly to S3 Parquet. |

## 2. Storage Lifecycle Break-Even Math

Do **not** blindly apply 30-day Infrequent Access or Glacier rules to buckets full of tiny files:
- **Minimum Billable Object Size**: S3 Standard-IA / One Zone-IA bills a **128 KB minimum** per object plus a **30-day minimum storage duration** and per-1,000 transition request fees. Transitioning 50 million 4 KB JSON logs into Glacier can *increase* your bill due to PUT/transition fees and 128 KB padding.
- **Correct Pattern**: Compact small logs into `16–128 MB` Parquet/Zstd batches before lifecycle transition, or use **S3 Intelligent-Tiering** (which skips `<128 KB` objects automatically) when access patterns are unpredictable.

## 3. Compute Rightsizing & Commitment Sequencing Matrix

| Step | Action | Target Threshold | Risk Mitigation |
| :--- | :--- | :--- | :--- |
| **1. Purge** | Delete unattached disks, idle ELBs (`RequestCount == 0` for 7d), zombie snapshots | 100% of verified orphans | Snapshot volume with `DeleteOnTermination` tag 14 days prior to purge. |
| **2. Tune** | EBS `gp2 -> gp3`; RDS/CloudSQL downsize; K8s VPA/HPA tuning | CPU P95 `<25%` over 30d | Never downsize stateful primaries during peak business hours; test P99 latency after. |
| **3. Shift** | x86 -> Graviton4/Axion ARM64; On-Demand batch -> Spot/Preemptible | Stateless/fault-tolerant pools | Multi-AZ, multi-instance-family Spot pools (`price-capacity-optimized`) + termination handler. |
| **4. Commit** | Compute Savings Plans / 1-yr CUDs | Cover `65–75%` of *post-Step-3* baseline | Keep `25–35%` elastic for Spot and scaling; never lock commitments for deprecating architectures. |
