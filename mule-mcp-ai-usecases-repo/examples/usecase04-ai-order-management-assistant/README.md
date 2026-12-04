# Use Case 04 — AI Order Management Assistant

A read-only reference implementation for retrieving order details, order status, shipment tracking and operational summaries through REST and MCP-style tool mappings.

## Run
`pip install -r requirements.txt`
`uvicorn backend.app:app --reload`
`python -m pytest -q`

## REST endpoints
- `GET /api/health`
- `GET /api/orders` (optional status filter)
- `GET /api/orders/{order_id}`
- `GET /api/orders/{order_id}/status`
- `GET /api/orders/{order_id}/tracking`
- `GET /api/orders/summary`

## MCP-style tools
`list_orders`, `get_order`, `get_order_status`, `get_shipment_tracking`, `get_order_summary`.

All fixtures are synthetic. The Python facade is transport-neutral, not a deployed MCP server. Mule XML is illustrative and needs validation in the target Anypoint runtime. No live ERP, OMS or carrier integration is claimed.
