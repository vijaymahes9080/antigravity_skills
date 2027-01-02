# Agentic RAG & Knowledge Engineering

## 1. Retrieval Pattern Selection

| Pattern | How It Works | Best Fit |
| :--- | :--- | :--- |
| **Traditional RAG** | Embed query → top-k vector → generate | Simple FAQ / small static docs |
| **Hybrid RAG** | Lexical (BM25) + dense vector + reciprocal rank fusion (RRF) | Default production baseline (handles exact IDs + semantics) |
| **Contextual Retrieval** | Prepend document/section context to chunks before indexing | Long technical docs & manuals |
| **Reranked RAG** | Retrieve wide (e.g., top-50) → cross-encoder rerank (top-5..8) | Precision-sensitive QA |
| **Adaptive RAG** | Router skips retrieval for general queries, deepens for hard ones | Latency/cost-sensitive mixed traffic |
| **Corrective RAG (CRAG)** | Evaluate retrieved relevance; rewrite/fallback search if weak | Noisy corpora or changing facts |
| **Self-RAG** | Critique support/faithfulness of draft against retrieved passages | High-accuracy grounded answers |
| **Agentic RAG** | Agent decomposes multi-hop queries, picks indexes/tools iteratively | Research, codebase + docs synthesis |
| **GraphRAG** | Combine entity/relation graph traversal with vector chunks | Multi-hop relationship & org/code knowledge |
| **Multimodal RAG** | Retrieve diagrams, tables, PDFs, screenshots alongside text | Engineering docs, slide decks, UI specs |

## 2. Storage Technology Guide

- **PostgreSQL + `pgvector`**: Best default when you already run Postgres (transactional ACLs, SQL joins, zero extra infra).
- **Qdrant / Weaviate / Milvus**: Dedicated high-scale vector databases with rich payload filtering & hybrid search.
- **FAISS**: Fast local/in-memory similarity index (no built-in persistence/ACL server — wrap cleanly).
- **Chroma**: Lightweight local prototyping and small embedded indexes.
- **Neo4j**: Dedicated property graph for multi-hop GraphRAG / entity relationships.
- **Local lexical/FTS (SQLite FTS5 / ripgrep)**: Zero-dependency, instant, exact-match local knowledge indexing.

## 3. Security & Grounding Invariants

- **Pre-filter ACLs (`LLM08:2025`)**: Enforce tenant/user authorization *before* similarity ranking, never after.
- **Citation & Provenance**: Track exact document ID, path/URL, section/line range, and freshness timestamp.
- **Conflict & Gap Detection**: Surface missing, stale, or contradictory sources explicitly — never blend contradictions silently or fabricate citations.
- **Evaluation**: Measure Recall@k, MRR/nDCG, faithfulness (claim support), and citation accuracy on a golden query set.
