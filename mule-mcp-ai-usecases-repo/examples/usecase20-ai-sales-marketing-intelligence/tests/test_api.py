from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_campaigns_and_leads():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/campaigns").json()["count"]==3
    assert client.get("/api/campaigns/CAM-101").json()["name"]=="Manufacturing AI Webinar"
    assert client.get("/api/leads").json()["count"]==6
    assert client.get("/api/leads",params={"status":"converted"}).json()["count"]==2
    assert client.get("/api/leads/UNKNOWN").status_code==404

def test_segments_and_opportunities():
    assert client.get("/api/segments").json()["count"]==4
    assert client.get("/api/opportunities").json()["count"]==4
    assert client.get("/api/opportunities",params={"campaign_id":"CAM-101"}).json()["count"]==2

def test_roi_metrics():
    data=client.get("/api/marketing/roi").json()
    assert data["total_spend_inr"]==830000
    assert data["illustrative_attributed_revenue_inr"]==2040000
    assert round(data["portfolio_roi_percent"],2)==145.78

def test_sales_performance_and_exceptions():
    data=client.get("/api/sales/performance").json()
    assert data["gross_pipeline_inr"]==2170000
    assert data["weighted_pipeline_inr"]==1257500
    assert len(data["reps"])==3
    assert client.get("/api/marketing/exceptions").json()["count"]>=1
