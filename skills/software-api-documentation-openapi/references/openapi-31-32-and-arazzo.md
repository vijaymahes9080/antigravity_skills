# OpenAPI 3.1/3.2, RFC 9457 & Arazzo 1.0 Reference

## 1. OpenAPI 3.1 / 3.2 Idioms (No 3.0 Legacy Quirks)

### Nullable & Discriminated Unions (JSON Schema 2020-12)
```yaml
openapi: 3.1.0
info:
  title: Billing Ledger API
  version: 2.1.0
components:
  schemas:
    Invoice:
      type: object
      required: [id, status, settledAt]
      additionalProperties: false
      properties:
        id:
          type: string
          format: uuid
        status:
          type: string
          enum: [pending, paid, void]
        settledAt:
          type: ["string", "null"]   # Replaces OpenAPI 3.0 `nullable: true`
          format: date-time
```

### Streaming Responses (OpenAPI 3.2 `itemSchema`)
For LLM token streams (`text/event-stream`) or NDJSON/JSONL exports:
```yaml
responses:
  "200":
    description: Stream of completion deltas
    content:
      application/jsonl:
        itemSchema:
          type: object
          required: [seq, delta]
          properties:
            seq: { type: integer }
            delta: { type: string }
```

---

## 2. RFC 9457 Problem Details Error Envelope
Every `4xx` and `5xx` response should reference a single canonical error schema:

```yaml
components:
  schemas:
    ProblemDetails:
      type: object
      required: [type, title, status]
      properties:
        type:
          type: string
          format: uri
          example: "https://api.example.com/errors/rate-limit-exceeded"
        title:
          type: string
          example: "Rate limit exceeded"
        status:
          type: integer
          example: 429
        detail:
          type: string
          example: "Workspace quota of 120 req/min exceeded; retry after 14s."
        instance:
          type: string
          format: uri
        traceId:
          type: string
```

---

## 3. Arazzo 1.0 Multi-Step Workflow Spec
Encode real multi-call journeys so both **Scalar** portals and **`redocly respect`** contract tests execute them deterministically:

```yaml
arazzo: 1.0.0
info:
  title: Auth & Resource Lifecycle
  version: 1.0.0
sourceDescriptions:
  - name: coreApi
    url: ./openapi.yaml
    type: openapi
workflows:
  - workflowId: create-and-verify-widget
    summary: Create a widget and verify read-after-write consistency
    inputs:
      type: object
      properties:
        widgetName: { type: string }
    steps:
      - stepId: createWidget
        operationId: coreApi.createWidget
        requestBody:
          contentType: application/json
          payload:
            name: $inputs.widgetName
        successCriteria:
          - condition: $statusCode == 201
        outputs:
          createdId: $response.body#/id
      - stepId: fetchWidget
        operationId: coreApi.getWidget
        parameters:
          - name: id
            in: path
            value: $steps.createWidget.outputs.createdId
        successCriteria:
          - condition: $statusCode == 200
          - condition: $response.body#/name == $inputs.widgetName
```

---

## 4. CI & Portal Pipeline Commands
```bash
# 1. Strict spec lint (enforce RFC 9457 errors, operationIds, securitySchemes)
npx @redocly/cli lint openapi.yaml --extends=recommended

# 2. Detect breaking changes against main branch before merge
npx @redocly/cli lint openapi.yaml
# Or with oasdiff:
# oasdiff breaking origin/main:openapi.yaml openapi.yaml --fail-on ERR

# 3. Run Arazzo workflow contract tests against local/staging server
npx @redocly/cli respect arazzo.yaml --server coreApi=http://127.0.0.1:8000

# 4. Serve Scalar interactive reference locally
npx @scalar/cli document serve openapi.yaml
```
