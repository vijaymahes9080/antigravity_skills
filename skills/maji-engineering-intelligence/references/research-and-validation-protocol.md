# Real-Time Research & Validation Protocol

## 1. Source Hierarchy
- **Tier 1 (Primary)**: Official documentation, original research papers, standards bodies (IETF, W3C, ISO), official security advisories (NVD, GHSA), official engineering blogs, release notes/changelogs.
- **Tier 2 (Peer-Reviewed & Consortia)**: IEEE, ACM, arXiv, USENIX, OWASP, CNCF, Linux Foundation, NIST, Google Research, Microsoft Research, Meta AI Research, OpenAI Research.
- **Tier 3 (Practitioner)**: Reputable technical publications, engineering case studies, verified GitHub repositories, technical community discussions.

## 2. 10-Step Real-Time Research Procedure
1. Understand the research question and constraints.
2. Identify the relevant engineering domain(s).
3. Search current, authoritative sources via `search_web`.
4. Retrieve original documentation and primary evidence.
5. Check publication dates and exact software/spec versions.
6. Compare multiple independent sources.
7. Identify conflicting findings or trade-offs.
8. Separate established facts from hypotheses.
9. Provide inline citations and direct source URLs.
10. State the exact date on which the research was performed.

## 3. Zero-Fabrication & Benchmark Disclosure Rules
- **Never fabricate**: Research papers, GitHub repositories, benchmarks, capabilities, versions, CVEs, or adoption stats.
- **Benchmark Disclosure**: Whenever citing or reporting benchmarks, specify:
  - Hardware (CPU/GPU/RAM)
  - Software & runtime versions
  - Dataset & workload profile
  - Measurement methodology (p50/p95/p99, cold vs. warm)
- Never compare numbers from unrelated environments as directly equivalent.

## 4. Technical Validation Checklist
Before finalizing any technical recommendation or implementation:
- [ ] **Correctness**: Logic, types, and edge cases verified.
- [ ] **Security**: Least privilege, input validation, no exposed secrets, authorized scope only.
- [ ] **Scalability & Performance**: Complexity, concurrency, and resource bounds checked.
- [ ] **Reliability & Maintainability**: Clean Architecture, tests added and executed, reproducible setup.
- [ ] **Cost & Compatibility**: OSS-first, free/practical tooling prioritized.
