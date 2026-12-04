# Use Case 08 — AI Procurement Assistant

A practical procurement visibility starter using synthetic suppliers, requisitions, purchase orders, goods receipts and approval states. It combines a FastAPI mock System API, a transport-neutral MCP tool facade and a MuleSoft API-led scaffold.

## Capabilities
- Search purchase requisitions and purchase orders
- Retrieve supplier profiles and purchase order details
- Track approval stages and outstanding approvals
- Identify procurement exceptions (late delivery, pending approval, budget variance)
- Summarize committed procurement spend by status

## Quick start
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn backend.app:app --reload
```
Browse `http://127.0.0.1:8000/docs`.

## Example calls
```bash
curl http://127.0.0.1:8000/api/procurement/summary
curl http://127.0.0.1:8000/api/purchase-orders?status=awaiting_approval
curl http://127.0.0.1:8000/api/suppliers/SUP-001
curl http://127.0.0.1:8000/api/procurement/exceptions
```

## MCP integration
`mcp_server/server.py` defines allow-listed tool schemas and an asynchronous dispatcher. It is transport-neutral; bind it to the MCP SDK/server transport used by your selected host before deployment.

## Safety
This starter is read-only. It does not create requisitions, approve orders, amend contracts, onboard suppliers, or release payments. Production authorization must enforce requester, approver, legal entity, cost centre, purchasing category and delegation-of-authority rules on the server. Never let the model approve its own recommendation.

## MuleSoft
The Mule project is a scaffold for API-led connectivity, not a runtime-certified application. Configure APIkit, backend connectors, secure properties, policies, error handling and environment-specific endpoints in Anypoint Studio.

## Validation
```bash
pytest -q
python tests/api_probe.py
```
All fixture data is synthetic and amounts are INR.
