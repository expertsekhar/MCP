# Use Case 06 — AI Customer 360 Insights (Release 1.0.0)

This project demonstrates a unified customer view by joining synthetic CRM, opportunity, support, billing and interaction data.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --host 127.0.0.1 --port 8096
```

In another terminal:

```bash
pytest -q
python tests/api_probe.py
```

API docs: http://127.0.0.1:8096/docs

## REST APIs

- GET /api/health
- GET /api/customers
- GET /api/customers/{customer_id}
- GET /api/customers/{customer_id}/insights

## MCP tool facade

Tools: `list_customers`, `get_entity_details(entityId)`, `get_customer_insights(customerId)`.

The facade in `mcp_server/server.py` is SDK/transport-neutral: it contains tool definitions and dispatch handlers, but is not yet wired to a running MCP SDK transport. Connect it to the MCP SDK and transport selected for your deployment.

## MuleSoft scaffold

The `mule/` folder contains a Mule 4 HTTP API flow and Maven project scaffold. It requires environment-specific connectors, API Manager policies, credentials, TLS, error mapping, DataWeave transformations and deployment configuration. It has not been validated in Mule runtime or Anypoint Studio.

## Architecture

```text
AI Agent / MCP Client
        |
        v
MCP Tool Facade
        |
        v
MuleSoft Customer 360 API
        |
        +--> CRM / Account Profile
        +--> Sales / Opportunities
        +--> Customer Support
        +--> Billing / Invoices
        +--> Customer Interactions
        |
        v
Consolidated Customer Profile + Risk Indicators
```

## Data and safety

All records are synthetic. This is a read-only demonstration. Risk flags are deterministic rule outputs, not validated predictions. Do not use the sample as a production customer data source or as an autonomous decision engine.

Before production use: enforce OAuth 2.0 / scoped authorization, TLS, input validation, rate limits, audit logging, sensitive-field redaction, retention controls, tenant isolation and human review for consequential actions.

See `docs/security-and-validation.md` for the validation checklist and limitations.
