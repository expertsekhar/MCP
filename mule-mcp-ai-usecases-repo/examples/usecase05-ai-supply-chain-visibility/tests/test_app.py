from fastapi.testclient import TestClient
from backend.app import app
from mcp_server.tools import TOOLS
client=TestClient(app)
def test_supplier_and_inventory():
 assert client.get("/api/suppliers").json()["count"]==3
 assert client.get("/api/suppliers/SUP-1003").json()["risk_tier"]=="high"
 assert client.get("/api/inventory?sku=INV-220").json()["items"][0]["available_qty"]==85
def test_shipments_and_purchase_orders():
 assert client.get("/api/shipments?status=delayed").json()["count"]==1
 assert client.get("/api/shipments/SHP-7003").json()["status"]=="exception"
 assert client.get("/api/purchase-orders?status=at_risk").json()["count"]==1
def test_exceptions_and_missing():
 data=client.get("/api/exceptions").json()
 assert data["count"]==4
 assert client.get("/api/shipments/UNKNOWN").status_code==404
 assert TOOLS["get_supply_chain_exceptions"]()["count"]==4
