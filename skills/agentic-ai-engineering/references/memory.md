# Agent Memory Engineering

## 1. Memory Taxonomy

| Category | Scope & Lifetime | Typical Storage | Example |
| :--- | :--- | :--- | :--- |
| **Working** | Current step/turn | In-prompt active context | Active tool outputs, scratch summary |
| **Short-Term** | Current session/task | Session state / Redis / checkpoint DB | Pending HITL approval, turn summary |
| **Long-Term** | Cross-session | Versioned files / DB / vector store | Project conventions, durable specs |
| **Episodic** | Past task runs | Structured run log / incident DB | Verified bug fixes & failure signatures |
| **Semantic** | Facts & entities | Knowledge base / graph / vector index | Architecture docs, domain glossary |
| **Procedural** | Repeatable workflows | `SKILL.md`, runbooks, scripts | Verified deployment & testing steps |
| **Task / Shared** | Multi-agent job | Scoped blackboard / workflow state | Subgoal artifacts & ownership locks |
| **User Preference** | Explicit user-approved | Authorized profile/config store | Formatting, stack, safety preferences |

## 2. Memory Governance Pipeline

1. **Authorized Extraction**: Store only explicitly useful, verified, non-sensitive facts — **never** auto-store every turn or secrets/PII.
2. **Deduplication & Consolidation**: Merge overlapping entries; keep one canonical version.
3. **Provenance & Expiration (TTL)**: Record source, timestamp, confidence, and expiry policy.
4. **Contradiction Detection**: Flag conflicts between new observations and stored facts instead of silently overwriting.
5. **Access Control**: Scope memory per user/tenant/project; never leak cross-session private data.
6. **Retention & Deletion**: Provide inspect, export, and delete controls for user-owned memory.
7. **Honesty Rule**: Never claim memory persistence across sessions when the runtime does not actually provide persistent storage.
