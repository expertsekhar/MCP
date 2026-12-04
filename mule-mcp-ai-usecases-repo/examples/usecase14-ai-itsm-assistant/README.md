# Use Case 14 — AI IT Service Management (ITSM) Assistant

A read-only, synthetic-data reference implementation for IT operations visibility: incident discovery, service requests, change calendar, SLA monitoring, knowledge search and operational summaries.

> Demonstration only. Records are synthetic. This assistant does not create, assign, close, prioritize or modify incidents; approve or implement changes; fulfill service requests; or execute remediation actions.

## Architecture

`IT user → AI agent → MCP tools → MuleSoft Experience/Process APIs → ITSM platform / CMDB / knowledge base`

The FastAPI service is an executable mock backend. The MCP facade is transport-neutral and is not connected to a production MCP SDK transport. The MuleSoft XML/Maven project is an implementation scaffold, not a runtime-certified application.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`. Run `pytest -q`; with the API running, run `python tests/api_probe.py`.

## API endpoints

- `GET /api/health`
- `GET /api/incidents`
- `GET /api/incidents/{incident_id}`
- `GET /api/service-requests`
- `GET /api/changes`
- `GET /api/sla/summary`
- `GET /api/knowledge`
- `GET /api/operations/summary`

## MCP tools

- `list_incidents(status?, priority?)`
- `get_incident(incident_id)`
- `list_service_requests(status?)`
- `list_changes(status?)`
- `get_sla_summary()`
- `search_knowledge(query)`
- `get_operations_summary()`

## Operational safeguards

Enforce SSO, role-based access, service/team boundaries, record-level authorization and audit trails. Knowledge articles and ticket descriptions are untrusted input. Keep the assistant advisory: all state changes, emergency actions, access grants and production changes must remain in established ITSM workflows with authorized human approval.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
