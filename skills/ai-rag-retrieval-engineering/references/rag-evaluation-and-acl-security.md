# RAG Evaluation, Ablation Testing & ACL Security

Without decoupled retrieval vs. generation metrics, teams waste weeks rewriting prompts when the real bug is that the right paragraph never entered the context window.

## 1. Golden Dataset & Decoupled Metrics

Build a golden evaluation set of >=50–100 realistic queries covering: (a) exact ID/code lookups, (b) paraphrased conceptual questions, (c) multi-section synthesis, and (d) unanswerable out-of-scope traps.

| Layer | Metric | Formula / Meaning | Production Target |
| :--- | :--- | :--- | :--- |
| **Retrieval** | **Recall@k** | Fraction of queries where *all* (or >=1) required golden chunks appear in top `k` | `>= 0.88` at `k=10` |
| **Retrieval** | **MRR** | Mean of `1 / rank_of_first_relevant_chunk` | `>= 0.75` |
| **Retrieval** | **nDCG@10** | Graded relevance accounting for rank decay | `>= 0.78` |
| **Generation** | **Faithfulness** | Fraction of answer claims entailed by retrieved context (0 parametric invention) | `>= 0.90` |
| **Generation** | **Abstention Accuracy** | Correctly refuses when evidence is absent instead of guessing | `>= 0.95` |

## 2. Ablation Matrix Discipline
Before adding a reranker, HyDE, or GraphRAG in production, run an ablation comparison against the exact same golden set:
1. `Baseline`: Dense-only top-5
2. `+BM25 + RRF`: Hybrid top-25 -> top-5
3. `+Contextual Headers`: Hybrid with enriched headers
4. `+Cross-Encoder Rerank`: Hybrid top-25 -> rerank top-6

Promote a stage *only* when the measured gain in `Recall@k` / `nDCG@10` / `Faithfulness` justifies its added P95 milliseconds and compute cost.

## 3. Pre-Filter ACLs & Prompt-Injection Hygiene
- **Mandatory Index-Level Pre-Filter**: Pass `{"tenant_id": caller.tenant_id, "role_acl": {"$in": caller.roles}}` directly into Qdrant/Weaviate/pgvector search filters. Never query globally and filter in Python afterward.
- **Automated Cross-Tenant Regression Test**: Seed Document X (`tenant_A`) with a unique canary phrase (`"Project Obsidian 7742"`), authenticate as `tenant_B`, query directly for `"Project Obsidian 7742"`, and assert `len(retrieved_chunks) == 0` in CI.
- **Ground-Truth Citation Check**: Post-process LLM output to verify every cited `[doc_id]` actually exists in the retrieved list for that turn; strip or flag hallucinated citations before returning to users.
