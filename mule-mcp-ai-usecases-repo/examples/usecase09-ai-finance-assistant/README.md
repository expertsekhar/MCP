# Use Case 09 — AI Finance Assistant

A read-only, practical finance visibility starter. It exposes synthetic invoices, payment records, receivables, cash-flow indicators and finance exceptions through a FastAPI mock System API and a transport-neutral MCP tool facade, with a MuleSoft API-led scaffold.

## Features
- Invoice search and detail retrieval
- Payment history and payment status
- Accounts receivable ageing and outstanding balances
- Cash-flow snapshot from synthetic receivables/payables
- Exception detection: overdue invoices, disputed invoices and unapplied receipts

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## API examples
```bash
curl http://127.0.0.1:8000/api/finance/summary
curl http://127.0.0.1:8000/api/invoices?status=overdue
curl http://127.0.0.1:8000/api/invoices/INV-9001
curl http://127.0.0.1:8000/api/finance/receivables-ageing
curl http://127.0.0.1:8000/api/finance/exceptions
```

## MCP integration
`mcp_server/server.py` defines an allow-listed, transport-neutral tool catalogue and dispatcher. Bind it to the MCP SDK/server transport selected by your host. It is not yet a live MCP server.

## Controls
This example is strictly read-only. It cannot post journals, modify invoices, initiate payments, issue refunds, change bank details or approve financial transactions. Production deployments must enforce identity, legal-entity and role-based authorization in the service layer, retain audit trails, mask bank/personal data and require human approval for financial actions.

## MuleSoft
The Mule project is an API-led scaffold, not runtime-certified. Configure connectors, policies, secure properties, error handling, logging and environment-specific endpoints in Anypoint Studio.

## Tests
```bash
pytest -q
python tests/api_probe.py
```
All data is synthetic and amounts are INR.
