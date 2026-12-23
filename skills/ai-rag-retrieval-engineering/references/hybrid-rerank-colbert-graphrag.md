# Hybrid Search, Reranking, ColBERT & GraphRAG

Match retrieval complexity to corpus structure—never pay GraphRAG indexing costs when hybrid search + a cross-encoder clears your Recall@10 target.

## 1. Vector Store Selection Guide

| Engine | Best Fit | Hybrid & Filtering Strengths | Operational Watchout |
| :--- | :--- | :--- | :--- |
| **`pgvector` / `pgvectorscale`** | Already on Postgres; strict ACID + SQL RLS | Native joins + PostgreSQL RLS + `tsvector` BM25 + DiskANN/HNSW | Pre-filtering selective tenant clauses on classic HNSW can starve `k`; enable `pgvector` iterative index scans |
| **Qdrant** | Dedicated high-QPS retrieval + rich payload filters | Built-in sparse+dense vectors, binary/scalar quantization, payload indexes | Size RAM vs `on_disk` mmap carefully for >50M vectors |
| **Weaviate** | Out-of-the-box BM25 + vector hybrid + multi-tenancy | Native tenant shards + `alpha` fusion | Monitor JVM/Go memory headroom during bulk re-indexing |
| **Milvus** | Massive billion-scale multi-partition clusters | GPU-accelerated indexes + hybrid search | Heavy distributed footprint (etcd/MinIO/Pulsar) overkill <10M vectors |
| **Chroma** | Local prototyping & lightweight embedded apps | Zero-ops local persistence | Not meant for multi-node HA or strict enterprise RLS |

## 2. Multi-Stage Hybrid + Cross-Encoder Pattern
```python
from sentence_transformers import CrossEncoder

# 1. Fetch top-30 from BM25 and top-30 from Dense (both pre-filtered by tenant_id)
# 2. Merge with Reciprocal Rank Fusion (k=60) -> take top 25 candidates
reranker = CrossEncoder("BAAI/bge-reranker-v2-m3", max_length=512)

def rerank_candidates(query: str, candidates: list[dict], top_n: int = 6) -> list[dict]:
    if not candidates:
        return []
    pairs = [[query, c["text"]] for c in candidates[:25]]
    scores = reranker.predict(pairs)
    ranked = sorted(zip(candidates[:25], scores), key=lambda x: float(x[1]), reverse=True)
    return [{**doc, "rerank_score": float(score)} for doc, score in ranked[:top_n]]
```
- **Maximal Marginal Relevance (MMR)**: If your top-6 chunks all come from nearly identical paragraphs of one FAQ, apply MMR (`lambda_mult=0.5..0.7`) *after* retrieval or deduplicate by `parent_doc_id` cap (max 2–3 chunks per document) to preserve evidence diversity.

## 3. When to Graduate to ColBERT or GraphRAG
- **Late Interaction (ColBERTv2 / Jina-ColBERT)**: Retain per-token vectors and score via `MaxSim` when single-vector compression loses fine-grained technical nuance (e.g., patent claims, dense API docs, chemical/medical terminology) and cross-encoder latency is too slow.
- **GraphRAG (Entity + Relation Traversal)**: Introduce *only* when queries require **global corpus synthesis** (*"What common root causes recur across 400 incident postmortems?"*) or **multi-hop relational traversal** (*"Which microservices depend transitively on deprecated auth library X?"*) that flat chunk proximity cannot answer. Keep flat hybrid RAG as the fast path and route global/multi-hop queries selectively.
