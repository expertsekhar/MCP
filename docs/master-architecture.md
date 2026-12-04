# Master architecture — MuleSoft + MCP enterprise AI use cases

## Reference flow

```text
Enterprise systems
  CRM | ERP | Finance | HR | SCM | ITSM | Content | Data platforms
                         |
                  MuleSoft System APIs
                         |
                 Process / orchestration APIs
                         |
                Experience / domain APIs
                         |
             Authentication + authorization
                         |
                MCP server / tool adapter
                         |
                  AI assistant / agent
                         |
       Grounded response + source references + audit
```

## Layer responsibilities

### Enterprise systems
Systems of record remain authoritative for customers, orders, invoices, contracts, employees, assets and operational transactions.

### MuleSoft API-led connectivity
- System APIs encapsulate source-specific access and canonicalize data.
- Process APIs combine domain capabilities and enforce business rules.
- Experience APIs provide consumer-specific, least-privilege contracts.
- API Manager policies provide authentication, rate limiting, threat protection and governance as configured for the deployment.

### MCP tool boundary
Expose narrowly scoped tools with typed inputs and predictable outputs. Tool descriptions must state permissions, data freshness, side effects and failure behavior. Validate every argument and authorize every request server-side; do not rely on the model to enforce access.

### AI assistant
The model selects tools and synthesizes responses. Treat retrieved records and documents as untrusted data. Preserve citations/record identifiers and clearly distinguish source facts, calculated metrics and model-generated interpretation.

## Security baseline

- OAuth 2.0/OIDC or enterprise identity integration, with service-to-service identity
- User identity propagation or a documented delegated-authorization model
- Resource-level and tenant-level authorization before data reaches the model
- Secrets externalized to approved secret management
- Audit logs for tool identity, caller, resource, action, timestamp and outcome
- PII minimization, retention controls and data residency review
- Prompt-injection defenses and untrusted-content isolation
- Human approval and separate write tools for high-impact actions
- Rate limits, timeouts, retries, idempotency and circuit breakers

## Read-only default

The examples generally use read-only tools. Production write operations should be separate, explicitly authorized workflows with validation, idempotency, human approval where required, and audit trails. A tool must never infer approval from natural-language intent alone.

## Observability

Correlate assistant request, MCP tool call, Mule API request and source-system transaction using a trace/correlation ID. Record latency, error class, authorization decision and source freshness without logging secrets or unnecessary personal data.
