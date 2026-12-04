from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_health():
    r = client.get("/api/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_contract_listing_and_detail():
    r = client.get("/api/contracts")
    assert r.status_code == 200
    assert r.json()["count"] == 3
    assert client.get("/api/contracts/CTR-1001").json()["contract_id"] == "CTR-1001"

def test_clause_search():
    r = client.get("/api/clauses/search", params={"q": "automatic renewal"})
    assert r.status_code == 200
    assert r.json()["count"] == 1

def test_obligations_and_risk_summary():
    assert client.get("/api/obligations", params={"status": "overdue"}).json()["count"] == 1
    summary = client.get("/api/contracts/risks/summary").json()
    assert summary["high_risk_clause_count"] == 2
    assert summary["overdue_obligation_count"] == 1

def test_not_found():
    assert client.get("/api/contracts/NO-SUCH-ID").status_code == 404
