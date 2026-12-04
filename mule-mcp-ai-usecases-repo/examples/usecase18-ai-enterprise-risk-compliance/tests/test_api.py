from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_risks():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/risks").json()["count"]==3
    assert client.get("/api/risks",params={"rating":"high"}).json()["count"]==2
    assert client.get("/api/risks/RSK-1001").json()["category"]=="cybersecurity"
    assert client.get("/api/risks/UNKNOWN").status_code==404

def test_controls_and_evidence():
    assert client.get("/api/controls").json()["count"]==4
    assert client.get("/api/controls",params={"status":"ineffective"}).json()["count"]==1
    assert client.get("/api/controls/CTL-2004").json()["status"]=="ineffective"
    assert client.get("/api/evidence",params={"control_id":"CTL-2004"}).json()["count"]==1

def test_findings_and_overdue():
    assert client.get("/api/audit/findings").json()["count"]==3
    overdue=client.get("/api/remediation/overdue").json()
    assert overdue["count"]==1
    assert overdue["items"][0]["finding_id"]=="FND-4001"

def test_compliance_summary():
    s=client.get("/api/compliance/summary").json()
    assert s["risk_count"]==3
    assert s["risks_by_rating"]=={"high":2,"medium":1,"low":0}
    assert s["evidence_missing"]==1
    assert s["open_findings"]==2
