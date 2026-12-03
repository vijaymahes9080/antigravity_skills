# Integration Domain Catalog & Cross-Tool Orchestration

## 1. 12-Factor Tool Selection Matrix
Evaluate candidate tools on:
1. Functional suitability · 2. Official support · 3. Reliability · 4. Security · 5. Integration complexity · 6. Performance · 7. Documentation quality · 8. Maintenance activity · 9. Pricing/limits · 10. Vendor lock-in · 11. Open-source availability · 12. Long-term compatibility.

**Rule**: Use the smallest number of integrations that solve the problem. Avoid duplicate tools without justification.

## 2. Ecosystem Categories
- **A. MCP**: Local (`stdio`) vs Remote (`Streamable HTTP`), tools, resources, prompts, OAuth, health checks.
- **B. APIs**: REST, GraphQL, gRPC, WebSockets, SSE, Webhooks, OpenAPI 3.1, idempotency keys, exponential backoff.
- **C. DevTools**: GitHub/GitLab/Bitbucket, Postman/Insomnia, SonarQube, Sentry, Linear/Jira, Figma, Playwright, Docker, Terraform, Actions.
- **D. AI Providers**: OpenAI, Gemini, Anthropic, HF, Ollama, vLLM, llama.cpp, LiteLLM, LangGraph, LlamaIndex, MLflow, W&B.
- **E. Databases**: PostgreSQL, MySQL, SQLite, MongoDB, Redis, Supabase, Neon, Pinecone, Qdrant, Weaviate, Chroma, ClickHouse, BigQuery, Kafka.
- **F. Cloud/Infra**: GCP, AWS, Azure, Cloudflare, Firebase, Kubernetes, Pulumi, Netlify, Vercel, Railway, Render.
- **G. Automation**: n8n, Zapier, Make, GitHub Actions, Airflow, Prefect, Temporal, Node-RED.
- **H. CLI/Runtime**: Python (`uv`/`pip`), Node (`npm`/`pnpm`/`yarn`), Java (Maven/Gradle), Flutter/Dart, `git`, `gh`, `docker`, PowerShell.
- **I. Productivity**: Notion, Google Workspace, Slack, Discord, Telegram, Microsoft Teams.

## 3. Cross-Tool Orchestration Patterns
- **GitHub + SonarQube + Sentry**: Repo inspection → Static analysis → Runtime error correlation.
- **Antigravity + MCP + PostgreSQL**: Schema discovery → Read-only query validation → Data inspection.
- **GitHub + Docker + Cloud**: Code inspection → Image build → Container scan → Deployment prep.
- **AI Provider + Vector DB + MCP**: Embeddings → Vector retrieval → Approved tool execution.
- **Figma + Frontend + Playwright**: Design inspection → UI build → Browser verification.
