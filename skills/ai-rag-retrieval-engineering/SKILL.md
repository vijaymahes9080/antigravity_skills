---
name: ai-rag-retrieval-engineering
description: Production Retrieval-Augmented Generation (RAG) with hybrid search (BM25 + Dense vector + RRF), late chunking, contextual enrichment, cross-encoder & ColBERT reranking, GraphRAG, pre-filter ACL security, and retrieval evaluation (Recall@k, MRR, nDCG, Faithfulness).
---

# AI RAG & Semantic Retrieval Engineering

Eighty percent of "LLM hallucinations" in knowledge applications are actually **retrieval failures**—sliced tables, missing exact-match IDs, stale chunks, or polluted context. Fix retrieval recall and precision quantitatively before touching generation prompts.

## 1. Scope & Routing Boundaries
- **Use for**: Document ingestion, structure-aware & late chunking, hybrid sparse+dense retrieval, Reciprocal Rank Fusion (RRF), cross-encoder / ColBERTv2 reranking, GraphRAG for multi-hop corpora, pre-retrieval ACL filtering, and retrieval/faithfulness benchmarking.
- **Do NOT use for**: Pure SQL analytics without unstructured text (`database-postgresql-performance-optimization`), training or fine-tuning base model weights, or standalone compliance red-teaming (`ai-evaluation-safety`).

## 2. Veteran Mental Model: Multi-Stage Funnel Under Strict ACLs
Never rely on "naive RAG" (fixed 500-token splitting + top-4 cosine similarity). High-reliability retrieval operates as a **three-stage funnel behind a mandatory tenant security gate**:
1. **Security Pre-Filter (Non-Negotiable)**: Enforce `tenant_id` / document ACL predicates *inside* the index query before similarity ranking—post-filtering leaks existence or yields empty top-k sets.
2. **High-Recall Stage (Hybrid + Structure/Context)**: Fuse lexical BM25 (exact SKUs, error codes, legal citations) with dense embeddings (paraphrases, concepts) via parameter-free RRF, enriched by contextual headers or late chunking.
3. **High-Precision Stage (Rerank / Late Interaction)**: Score the top 30–50 candidates with a cross-encoder (`bge-reranker-v2-m3`, Cohere Rerank) or token-level ColBERT MaxSim, sending only the sharpest 5–8 chunks in optimal order to the LLM.

## 3. Production Pipeline & Execution Workflow

### Step 1: Probe Installed Retrieval, Vector & Eval Stack
```powershell
python -c "import importlib.util; pkgs=['qdrant_client','pgvector','rank_bm25','sentence_transformers','ragas','llama_index']; print({p: bool(importlib.util.find_spec(p)) for p in pkgs})"
```

### Step 2: Structure-Aware Ingestion & Contextual Enrichment
Preserve Markdown/HTML headings, tables, and code blocks instead of blind fixed-character slicing. Apply **contextual enrichment** (prefixing each chunk with document title, section path, and effective date) or **late chunking** (pooling token embeddings after encoding the full document) per [references/chunking-and-contextual-enrichment.md](references/chunking-and-contextual-enrichment.md).

### Step 3: Hybrid BM25 + Dense Retrieval with RRF & Reranking
Run sparse and dense queries concurrently under identical ACL filters, fuse with RRF ($k=60$), and rerank top candidates—see [references/hybrid-rerank-colbert-graphrag.md](references/hybrid-rerank-colbert-graphrag.md) for vector DB trade-offs (`pgvector`, Qdrant, Weaviate, Milvus), ColBERTv2, and GraphRAG decision thresholds:

```python
def reciprocal_rank_fusion(
    ranked_lists: list[list[str]],
    k: int = 60,
) -> list[tuple[str, float]]:
    scores: dict[str, float] = {}
    for results in ranked_lists:
        for rank, doc_id in enumerate(results, start=1):
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda item: item[1], reverse=True)
```

### Step 4: Grounded Generation & Golden-Set Ablation
Pin embedding model IDs + dimensions alongside index metadata (re-indexing is required if embedding models change), cite chunk IDs explicitly in answers, and validate every pipeline tweak with ablation runs documented in [references/rag-evaluation-and-acl-security.md](references/rag-evaluation-and-acl-security.md).

## 4. Failure-Mode Matrix & War Stories

| Failure Mode | Production Symptom | Root Cause | Hard Mitigation |
| :--- | :--- | :--- | :--- |
| **Dense-Only Blind Spot** | Searches for `"ERR_4091"` or SKU `"XJ-90"` return unrelated prose | Bi-encoders smooth rare alphanumeric tokens into generic neighborhoods | Mandatory BM25 / sparse SPLADE leg fused via RRF |
| **Table & Header Decapitation** | Financial figure retrieved without units, year, or row header | Fixed 500-char splitter cuts Markdown tables mid-row | Split by AST/Markdown headers; keep tables atomic + prepend contextual summary |
| **ACL Leakage / Empty Top-K** | Unauthorized snippets surface, or authorized users get 0 hits | Filtering permissions *after* fetching global top-10 vectors | Enforce metadata/RLS `tenant_id` pre-filter inside HNSW/BM25 query |
| **Semantic Cache / Stale Index Drift** | Deleted or updated policy PDFs still quoted for weeks | Ingestion pipeline appends without tombstoning old `doc_hash` | Content-hash upsert + `source_version` / deletion tombstone sweep |
| **Reranker Latency Cliff** | P95 latency spikes >2.5 s when reranking 100 long chunks | Cross-encoder scales linearly with `(candidates * chunk_tokens)` | Cap reranker input at top 25–30 chunks (`<=512` tokens each) on GPU/ONNX |

## 5. Quantitative Verification Gates
- **Retrieval Quality (Golden Dataset >= 50 Queries)**: `Recall@10 >= 0.88`, `MRR >= 0.75`, `nDCG@10 >= 0.78` before enabling generation tweaks.
- **Generation Groundedness**: `Faithfulness >= 0.90` (`ragas` / Opik atomic-claim check) with verifiable `[source_id]` citations and explicit abstention (`"Insufficient evidence in indexed sources"`) on unanswerable queries.
- **Security & Parity**: Automated ACL test proves unauthorized tenant receives `0` leaked chunks; dimension & embedding-model version match verified at startup.

## 6. Antigravity Workflow Hooks (`/grill-me`, `/learn`, `/boost`, `/automatic-choose-skills`)
- **`/grill-me` (Pre-Architecture Scoping)**: Ask one question at a time with defaults: (1) *Does the corpus contain exact codes/tables/multi-hop relationships requiring BM25 + GraphRAG, or mostly prose Q&A?* (2) *What tenant/document-level ACL model must filter every query before ranking?* (3) *What is the corpus update SLA (real-time webhook vs nightly batch) and end-to-end P95 latency budget?*
- **`/boost` (Deep Reasoning Escalation)**: Engage `/boost` when diagnosing stubborn recall plateaus on multi-hop technical manuals, designing GraphRAG entity-resolution pipelines, or tuning pgvector HNSW `ef_search`/iterative-scan trade-offs at 10M+ chunks.
- **`/learn` (Post-Incident Capture)**: Whenever an ungrounded answer traces back to a bad chunk split, missed acronym, or stale vector tombstone, log the failing query + missing chunk ID in the golden eval set and record the structural fix for `learning_proposal.md`.
- **`/automatic-choose-skills` Handoffs**:
  - Postgres `pgvector` HNSW indexing, partitioning & RLS -> `database-postgresql-performance-optimization`
  - Faithfulness, toxicity & indirect-injection eval suites -> `ai-evaluation-safety`
  - Agentic multi-step query planning & tool wrappers -> `ai-agent-architect`
  - Large-scale ETL ingestion & incremental document CDC -> `data-engineering-pipelines`
  - PII scrubbing prior to embedding generation -> `privacy-engineering`
