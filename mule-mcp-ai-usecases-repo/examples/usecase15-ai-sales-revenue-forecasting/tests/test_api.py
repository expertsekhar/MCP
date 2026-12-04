from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_opportunity_lookup():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/opportunities").json()["count"]==5
    assert client.get("/api/opportunities/OP-1001").json()["account"]=="Acme Industries"
    assert client.get("/api/opportunities/UNKNOWN").status_code==404

def test_filters():
    assert client.get("/api/opportunities",params={"stage":"Negotiation"}).json()["count"]==1
    assert client.get("/api/opportunities",params={"owner":"Riya Sharma"}).json()["count"]==2

def test_forecast_math():
    result=client.get("/api/forecast").json()
    assert result["gross_pipeline"]==2170000
    assert result["weighted_pipeline"]==1225500
    assert result["closed_won_value"]==240000

def test_stage_forecast_and_risk_flags():
    stages=client.get("/api/forecast/stages").json()["stages"]
    assert stages["Proposal"]["count"]==1
    risks=client.get("/api/deal-risks").json()
    ids={x["opportunity_id"] for x in risks["items"]}
    assert "OP-1002" in ids
    assert "OP-1004" in ids

def test_sales_performance():
    result=client.get("/api/sales/performance").json()["owners"]
    assert result["Arjun Das"]["closed_won_value"]==240000
    assert result["Riya Sharma"]["gross_pipeline"]==1270000
