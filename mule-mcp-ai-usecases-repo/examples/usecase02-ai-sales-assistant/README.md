# Use Case 02 — AI Sales Assistant

A read-only reference implementation for an AI assistant to explore synthetic CRM accounts, opportunities, pipeline forecasts and campaign activity.

## Run
`pip install -r requirements.txt`
`uvicorn backend.app:app --reload`
`python -m pytest -q`

## REST endpoints
- `GET /api/health`
- `GET /api/accounts`
- `GET /api/accounts/{account_id}`
- `GET /api/opportunities`
- `GET /api/opportunities/{opportunity_id}`
- `GET /api/forecast`
- `GET /api/campaigns`

## MCP-style tools
`list_accounts`, `get_account_details`, `list_opportunities`, `get_opportunity`, `get_sales_forecast`, `get_marketing_campaigns`.

All fixtures are synthetic. The sample tools are read-only; no CRM updates, quotes, pricing changes or opportunity-stage mutations are supported. The Python facade is transport-neutral and is not a live MCP transport. Mule XML is illustrative and requires runtime validation.
