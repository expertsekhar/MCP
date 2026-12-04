from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)
def test_health(): assert client.get("/api/health").json()["status"]=="ok"
def test_summary_totals():
    d=client.get("/api/procurement/summary").json()
    assert d["purchase_order_count"]==3 and d["total_order_value"]==848000
    assert d["awaiting_approval_value"]==420000 and d["at_risk_value"]==310000
def test_supplier_lookup():
    assert client.get("/api/suppliers/SUP-001").status_code==200
    assert client.get("/api/suppliers/UNKNOWN").status_code==404
def test_po_filters():
    rows=client.get("/api/purchase-orders",params={"status":"at_risk"}).json()
    assert [x["po_id"] for x in rows]==["PO-8103"]
def test_requisition_filter():
    rows=client.get("/api/requisitions",params={"status":"pending_approval"}).json()
    assert [x["requisition_id"] for x in rows]==["PR-3001"]
def test_exceptions():
    d=client.get("/api/procurement/exceptions").json()
    assert len(d["late_orders"])==1 and len(d["awaiting_approval"])==1 and len(d["budget_variances"])==1
