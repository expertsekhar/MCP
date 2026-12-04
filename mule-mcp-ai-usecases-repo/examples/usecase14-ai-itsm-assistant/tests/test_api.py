from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_incidents():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/incidents").json()["count"]==4
    assert client.get("/api/incidents/INC-4001").json()["priority"]=="P2"

def test_incident_filters_and_not_found():
    assert client.get("/api/incidents",params={"priority":"P1"}).json()["count"]==1
    assert client.get("/api/incidents/UNKNOWN").status_code==404

def test_requests_and_changes():
    assert client.get("/api/service-requests").json()["count"]==3
    assert client.get("/api/service-requests",params={"status":"awaiting_approval"}).json()["count"]==1
    assert client.get("/api/changes",params={"status":"scheduled"}).json()["count"]==1

def test_sla_and_operations_summary():
    sla=client.get("/api/sla/summary").json()
    assert sla["open_incidents"]==3
    assert sla["breached_incidents"]==1
    summary=client.get("/api/operations/summary").json()
    assert summary["priority_1_open"]==1

def test_knowledge_search():
    result=client.get("/api/knowledge",params={"q":"ERP latency"}).json()
    assert result["count"]==1
