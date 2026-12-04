# Use Case 01 — AI Customer Support Agent

Read-only reference implementation for an AI assistant to retrieve support tickets, customer context and support workload through REST APIs and a transport-neutral MCP-style facade.

## Run
`pip install -r requirements.txt`
`uvicorn backend.app:app --reload`
`python -m pytest -q`

## REST
- `GET /api/health`
- `GET /api/tickets?status=&priority=&customer_id=`
- `GET /api/tickets/{ticket_id}`
- `GET /api/customers/{customer_id}/support-context`
- `GET /api/support/summary`
- `GET /api/support/exceptions`

## Tools
`list_tickets`, `get_ticket`, `get_customer_support_context`, `get_support_summary`, `list_support_exceptions`.

All data is synthetic. All operations are read-only. The Python facade is transport-neutral, not a deployed MCP server; the Mule scaffold is illustrative and requires Anypoint/Mule runtime validation. Python tests do not prove live integration or production readiness.
