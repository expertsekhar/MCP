from fastapi.testclient import TestClient
from backend.app import app
from mcp_server.tools import TOOLS
client=TestClient(app)
def test_orders_and_filters():
 assert client.get("/api/orders").json()["count"]==3
 assert client.get("/api/orders?status=shipped").json()["count"]==1
 assert client.get("/api/orders/ORD-1001").json()["customer_id"]=="CUS-101"
def test_status_tracking_and_unassigned():
 assert client.get("/api/orders/ORD-1003/status").json()["status"]=="delayed"
 assert client.get("/api/orders/ORD-1001/tracking").json()["tracking_number"]=="TRK-SYN-7001"
 assert client.get("/api/orders/ORD-1002/tracking").status_code==404
def test_summary_and_missing_order():
 data=client.get("/api/orders/summary").json()
 assert data["order_count"]==3 and data["shipment_exceptions"]==1
 assert client.get("/api/orders/UNKNOWN").status_code==404
 assert TOOLS["get_order_status"]("ORD-1001")["status"]=="shipped"
