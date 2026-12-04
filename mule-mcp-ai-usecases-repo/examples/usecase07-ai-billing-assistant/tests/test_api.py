from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)
def test_health(): assert client.get("/api/health").json()["status"]=="ok"
def test_summary_reconciles():
    d=client.get("/api/billing/summary").json()
    assert d["total_invoiced"]==651000 and d["total_outstanding"]==321000 and d["overdue_amount"]==89000
def test_invoice_filters():
    rows=client.get("/api/invoices",params={"status":"overdue"}).json()
    assert [x["invoice_id"] for x in rows]==["INV-2026-1003"]
def test_account_and_payments():
    assert client.get("/api/customers/C1001/account").status_code==200
    assert len(client.get("/api/customers/C1001/payments").json())==2
def test_missing_invoice_is_404(): assert client.get("/api/invoices/UNKNOWN").status_code==404
def test_exceptions():
    d=client.get("/api/billing/exceptions").json()
    assert len(d["overdue_invoices"])==1 and len(d["unapplied_payments"])==1
