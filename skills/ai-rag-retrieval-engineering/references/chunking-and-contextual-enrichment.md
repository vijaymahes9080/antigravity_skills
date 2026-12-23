# Chunking, Late Chunking & Contextual Enrichment

Bad chunk boundaries destroy retrieval before an embedding model ever sees a token.

## 1. Chunking Strategy Decision Matrix

| Document Type | Recommended Splitter | Target Size & Overlap | Critical Preservation Rule |
| :--- | :--- | :--- | :--- |
| **Markdown / Technical Docs** | Header-aware + recursive splitter | 350–600 tokens, 10–15% overlap | Prepend `# H1 > ## H2 > ### H3` breadcrumb to every chunk |
| **Financial / Spec PDFs** | Layout-aware parser (Docling / Unstructured) | Atomic tables + 400-token prose | Never split a table across chunks; store Markdown table + prose caption together |
| **Source Code** | Tree-sitter AST splitter | Function / class boundaries | Include file path, module imports, and enclosing class signature |
| **Conversational / Tickets** | Turn/episode window | Full resolved thread or sliding 6-turn window | Attach ticket status, product area, and resolution outcome metadata |

## 2. Parent-Child Retrieval & Contextual Enrichment
- **Parent-Child (Small-to-Big)**: Embed small 200–300 token child chunks for razor-sharp semantic matching, but fetch their 1,200-token parent section (stored in docstore/Postgres) when hydrating the LLM prompt so reasoning never lacks surrounding context.
- **Contextual Retrieval Headers**: During offline ingestion, prepend a concise 1–2 sentence contextual header situating the chunk within its parent document (e.g., *"From Q3 2026 ACME Security Policy, Section 4.2 Key Rotation: ..."*). This eliminates pronoun/subject ambiguity ("the threshold increases by 10%" -> *which threshold?*) and feeds both BM25 and dense vectors.

## 3. Late Chunking (2026 Long-Context Embeddings)
When using long-context embedding backbones (8k–32k token window, e.g., Jina v3 / modern multi-vector encoders):
1. Tokenize and run the transformer pass over the **entire document** (or large chapter) *first*, so every token's hidden state attends to global cross-references and coreferences.
2. Apply mean pooling across token spans corresponding to chunk boundaries *after* transformer attention (**late chunking**).
3. Result: Pronouns and section-dependent terms inside chunk 14 retain global semantic grounding without paying LLM inference costs to rewrite every chunk.

## 4. PII Scrubbing & Content-Hash Idempotency
- **Pre-Embedding Redaction**: Strip SSNs, raw credentials, payment tokens, and unauthorized PII *before* generating embeddings—inverted vectors can leak memorized patterns, and deleting raw text without purging vectors leaves compliance gaps.
- **Deterministic Chunk IDs**: Compute `chunk_id = sha256(f"{source_uri}:{doc_version}:{chunk_index}:{text}")` and delete orphaned chunks whenever `source_uri` updates to a new `doc_version`.
