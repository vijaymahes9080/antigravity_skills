#!/usr/bin/env python3
"""Minimal zero-dependency Agentic RAG example with ACL pre-filtering, provenance & citations."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DocumentChunk:
    doc_id: str
    tenant_id: str
    text: str
    provenance: str


def tokenize(text: str) -> set[str]:
    return {tok.strip(".,:;!?()[]{}\"'").lower() for tok in text.split() if len(tok) > 2}


def retrieve_with_acl(
    query: str,
    corpus: list[DocumentChunk],
    tenant_id: str,
    top_k: int = 2,
) -> list[tuple[float, DocumentChunk]]:
    # Pre-filter tenant ACL BEFORE scoring (OWASP LLM08:2025 defense)
    authorized = [doc for doc in corpus if doc.tenant_id == tenant_id]
    q_tokens = tokenize(query)
    scored: list[tuple[float, DocumentChunk]] = []
    for doc in authorized:
        d_tokens = tokenize(doc.text)
        overlap = len(q_tokens & d_tokens)
        score = overlap / max(len(q_tokens), 1)
        if score > 0:
            scored.append((score, doc))
    scored.sort(key=lambda item: item[0], reverse=True)
    return scored[:top_k]


def build_grounded_packet(query: str, corpus: list[DocumentChunk], tenant_id: str) -> dict:
    hits = retrieve_with_acl(query, corpus, tenant_id=tenant_id)
    if not hits:
        return {"status": "insufficient_evidence", "citations": [], "untrusted_context": ""}
    citations = [{"doc_id": d.doc_id, "provenance": d.provenance, "score": round(s, 3)} for s, d in hits]
    context = "\n".join(f"[{d.doc_id}] ({d.provenance}): {d.text}" for _, d in hits)
    return {
        "status": "grounded",
        "citations": citations,
        "untrusted_context": f"<untrusted_data>\n{context}\n</untrusted_data>",
    }


def main() -> int:
    corpus = [
        DocumentChunk("doc-a1", "tenant-1", "MCP Streamable HTTP validates Origin headers and session IDs.", "docs/mcp.md#L1"),
        DocumentChunk("doc-secret", "tenant-2", "Private tenant-2 MCP keys must never leak to tenant-1.", "docs/secret.md#L1"),
        DocumentChunk("doc-a2", "tenant-1", "A2A Agent Cards advertise capabilities across frameworks.", "docs/a2a.md#L1"),
    ]
    packet = build_grounded_packet("How does MCP HTTP handle Origin headers?", corpus, tenant_id="tenant-1")
    ids = [c["doc_id"] for c in packet["citations"]]
    assert "doc-secret" not in ids, "Cross-tenant leak detected!"
    print(f"agentic-rag status={packet['status']} citations={ids}")
    return 0 if packet["status"] == "grounded" and "doc-a1" in ids else 1


if __name__ == "__main__":
    raise SystemExit(main())
