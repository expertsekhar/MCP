# Use Case 07 — AI Billing Assistant

A practical, read-only billing assistant built around a mock REST billing API, an MCP-style tool facade, and a MuleSoft API-led integration scaffold.

## Business capabilities
- Retrieve customer billing accounts and invoices
- Explain invoice status, due dates, and outstanding balances
- Review payment history and unapplied payments
- Identify overdue invoices and summarize receivables
- Answer natural-language questions through bounded, read-only tools

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```
Open `http://127.0.0.1:8000/docs`.

## Example requests
```bash
curl http://127.0.0.1:8000/api/billing/summary
curl http://127.0.0.1:8000/api/invoices?status=overdue
curl http://127.0.0.1:8000/api/customers/C1001/account
curl http://127.0.0.1:8000/api/customers/C1001/payments
```

## MCP-style tools
The facade in `mcp_server/server.py` publishes tool definitions and dispatches calls to the REST API. It is deliberately SDK/transport-neutral; connect it to the MCP Python SDK transport of your choice before exposing it to an MCP host.

## Safety boundary
This starter is strictly read-only. It does not initiate payments, issue refunds, alter invoices, or change customer payment methods. Production deployments must add identity propagation, tenant scoping, authorization per customer/account, audit logging, rate limits, secrets management, and data minimization. Never allow an LLM to infer or fabricate payment completion.

## MuleSoft
`mule/` contains an Anypoint Studio project scaffold illustrating API-led routing. It is a starting point, not a runtime-certified Mule application. Configure HTTP Listener, APIkit, connectors, secure properties, and error handling in Studio for your target Mule runtime.

## Validate
```bash
pytest -q
python tests/api_probe.py
```

All records are synthetic demo data. Currency is INR.
