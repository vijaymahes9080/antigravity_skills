---
name: platform-engineering
description: Architect and operate Internal Developer Platforms (IDPs), Backstage service catalogs, self-service infrastructure APIs, golden paths, developer experience (DevEx) metrics, DORA tracking, and platform orchestration.
---

# Master Platform Engineering & Internal Developer Platforms (IDP)

## 1. Intended Role & Domain
- **Primary Domain**: Cloud, DevOps & Internal Developer Platforms
- **Target Roles**: Platform Engineer, DevEx Lead, Cloud Infrastructure Architect
- **Architectural Layer**: Layer 2 (Specialized Technical Skills)

## 2. Activation Conditions & Exclusions
- **Direct Triggers**: `"platform engineering"`, `"internal developer platform"`, `"idp"`, `"backstage catalog"`, `"golden path"`, `"self-service infrastructure"`, `"scorecards"`, `"devex"`, `"dora metrics"`, `"developer portal"`.
- **Contextual Inferences**: Standardizing microservice scaffolding, reducing cognitive load, automating self-service DB/infra provisioning, or tracking service ownership.
- **Explicit Exclusions**:
  - Writing isolated business logic for a single microservice.
  - Client-side UI design -> use `frontend-interface-design-system`.

## 3. Real-Time Execution & Research Workflow
1. **Inspect Existing Platform & Catalog Files**:
   ```bash
   find . -maxdepth 4 \( -name "catalog-info.yaml" -o -name "*template*.yaml" -o -name "*crossplane*" \) 2>/dev/null
   ```
2. **Define Golden Path Software Template (`template.yaml`)**:
   - Encode Docker, CI/CD, Prometheus telemetry, and OWASP/secret-scanning defaults into a single Backstage/Port template:
   ```yaml
   apiVersion: scaffolder.backstage.io/v1beta3
   kind: Template
   metadata:
     name: modern-microservice-golden-path
     title: Production-Ready Microservice
     description: Scaffolds a TypeScript microservice with CI/CD, Docker, and telemetry.
   spec:
     owner: platform-team
     type: service
     parameters:
       - title: Service Configuration
         required: [component_id, owner]
         properties:
           component_id: { title: Service Identifier, type: string }
           owner: { title: Owning Team, type: string }
     steps:
       - id: fetch-base
         action: fetch:template
         input: { url: ./skeleton, values: { component_id: "${{ parameters.component_id }}", owner: "${{ parameters.owner }}" } }
       - id: register-catalog
         action: catalog:register
         input: { catalogInfoUrl: "https://github.com/my-org/${{ parameters.component_id }}/blob/main/catalog-info.yaml" }
   ```
3. **Register Services (`catalog-info.yaml`)**:
   - Enforce `spec.owner`, `spec.lifecycle`, and `spec.system` on every service.
4. **Self-Service Infra & Scorecards**:
   - Expose infra primitives via Crossplane CRDs or Terraform modules; enforce maturity gates (CI passing, Sentry/PagerDuty mapped, non-root containers).
5. **Instrument DORA Metrics**:
   - Track Deployment Frequency, Lead Time for Changes, Change Failure Rate, and MTTR.

## 4. Efficiency, Effectiveness & Creativity
- **Zero-Ticket Provisioning**: Design golden paths so developers provision compliant services + DBs in <5 minutes without infra tickets.
- **RBAC & Vault Defaults**: Bake non-root container users and HashiCorp Vault / AWS Secrets Manager integration into every skeleton.
- **Live Schema & GitOps Sync**: Use `search_web` for latest Backstage `scaffolder.backstage.io/v1beta3` or Crossplane provider schemas; use `gh pr create` to open golden-path template PRs with automated schema validation.

## 5. Verification Gates & Quality Standards
- Validate `catalog-info.yaml` and `template.yaml` against Backstage schema in CI.
- Test end-to-end template scaffolding in a sandboxed repo/namespace.

## 6. Anti-Patterns & Edge Cases
- **Snowflake Templates**: Requiring manual post-scaffold edits defeats the golden path—automate all wiring.
- **Jinja/Nunjucks Syntax Errors**: Validate template expressions locally before merging.

## 30-Year Veteran Mastery, Innovation & 2026–2040 Invariants
- **Golden Paths Over Iron Gates**: Make the secure, observable, fast path the *easiest* path for developers—self-service templates beat ticket queues every time.
- **Measure Developer Flow**: Track lead time, deploy frequency, change failure rate, and MTTR alongside qualitative DevEx friction—prune platforms that slow shipping.
- **Treat the Platform as a Product**: Version internal APIs, document migration paths, and earn adoption through reliability and ergonomics.
