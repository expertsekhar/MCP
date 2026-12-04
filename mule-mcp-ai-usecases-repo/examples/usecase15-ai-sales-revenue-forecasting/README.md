# Use Case 15 — AI Sales & Revenue Forecasting Assistant

A read-only, synthetic-data reference implementation for sales pipeline visibility, weighted revenue forecasting, deal-risk signals, stage analysis and sales performance summaries.

> Demonstration only. All opportunities and amounts are synthetic. Forecasts are deterministic illustrations, not commitments or accounting revenue. No opportunity updates, quote generation, pricing changes, discount approvals or sales commitments are supported.

## Architecture

`Sales user → AI agent → MCP tools → MuleSoft Experience/Process APIs → CRM / CPQ / ERP`

The FastAPI backend is executable with fixture data. The MCP facade is transport-neutral and is not connected to a production MCP SDK transport. The MuleSoft XML/Maven project is a scaffold, not a runtime-certified application.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`. Run `pytest -q`; with the API running, execute `python tests/api_probe.py`.

## API endpoints

- `GET /api/health`
- `GET /api/opportunities`
- `GET /api/opportunities/{opportunity_id}`
- `GET /api/forecast`
- `GET /api/forecast/stages`
- `GET /api/deal-risks`
- `GET /api/sales/performance`

## MCP tools

- `list_opportunities(stage?, owner?)`
- `get_opportunity(opportunity_id)`
- `get_revenue_forecast()`
- `get_stage_forecast()`
- `get_deal_risks()`
- `get_sales_performance()`

## Forecast methodology

Weighted pipeline = sum of opportunity amount × probability. The demo also reports gross pipeline, stage distribution and close-date buckets. Risk flags use explicit fixture conditions such as overdue close date, stale opportunity and low probability. These are triage signals, not predictive model outputs.

Production systems should use calibrated historical conversion rates, forecast category governance, fiscal calendars, currency normalization and explainable assumptions. The assistant must not change CRM records or make pricing/commitment decisions.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
