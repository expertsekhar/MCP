# Use Case 05 — AI Supply Chain Visibility

A read-only reference implementation for supplier, inventory, purchase order, shipment and supply-chain exception visibility.

## Run
`pip install -r requirements.txt`
`uvicorn backend.app:app --reload`
`python -m pytest -q`

## REST endpoints
- `GET /api/health`
- `GET /api/suppliers`
- `GET /api/suppliers/{supplier_id}`
- `GET /api/inventory` (optional SKU filter)
- `GET /api/shipments` (optional status filter)
- `GET /api/shipments/{shipment_id}`
- `GET /api/purchase-orders` (optional status filter)
- `GET /api/exceptions`

## MCP-style tools
`list_suppliers`, `get_supplier`, `get_inventory`, `list_shipments`, `get_shipment`, `list_purchase_orders`, `get_supply_chain_exceptions`.

Fixtures are synthetic. APIs are read-only. The Python facade is transport-neutral, not a deployed MCP transport; the Mule XML is illustrative and requires runtime validation. No live ERP, WMS, TMS or supplier-network integration is claimed.
