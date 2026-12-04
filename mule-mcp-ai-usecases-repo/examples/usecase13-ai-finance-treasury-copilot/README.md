# Use Case 13 — AI Finance & Treasury Co-Pilot

A read-only, synthetic-data reference implementation for finance operations visibility: receivables, payables, cash-flow snapshots, treasury positions, liquidity projections and financial exceptions.

> Demonstration only. Figures are synthetic and illustrative, not accounting records, bank balances, investment advice or a treasury instruction system. No payment, journal, bank transfer, reconciliation or approval mutation is supported.

## Architecture

`Finance user → AI agent → MCP tools → MuleSoft APIs → Finance data services → ERP / TMS / bank feeds`

The FastAPI service is an executable mock backend. The MCP facade is transport-neutral and is not connected to a production MCP SDK transport. The MuleSoft XML/Maven project is an implementation scaffold, not a runtime-certified application.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

API docs: `http://127.0.0.1:8000/docs`. Run tests with `pytest -q`; with the API running, run `python tests/api_probe.py`.

## API endpoints

- `GET /api/health`
- `GET /api/receivables`
- `GET /api/payables`
- `GET /api/cashflow`
- `GET /api/treasury/positions`
- `GET /api/treasury/forecast`
- `GET /api/finance/summary`
- `GET /api/finance/exceptions`

## MCP tools

- `get_finance_summary()`
- `list_receivables(status?)`
- `list_payables(status?)`
- `get_cashflow_snapshot()`
- `get_treasury_positions()`
- `get_liquidity_forecast()`
- `get_financial_exceptions()`

## Controls and caveats

Production deployment requires SSO, role-based access, entity/legal-entity scoping, field-level controls, data lineage, freshness indicators, audit logging and reconciliation to authoritative ledgers. The assistant must distinguish booked, forecast, pending and illustrative values. It must not initiate or approve transactions or produce autonomous financial decisions.

See [architecture](docs/architecture.md), [security](docs/security.md) and [MuleSoft guide](docs/mulesoft-implementation.md).
