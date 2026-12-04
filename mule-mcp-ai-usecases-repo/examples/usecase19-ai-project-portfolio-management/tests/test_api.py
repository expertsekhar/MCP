from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_projects_filters_and_detail():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/projects").json()["count"]==4
    assert client.get("/api/projects",params={"health":"red"}).json()["count"]==1
    assert client.get("/api/projects/PRJ-1001").json()["name"]=="ERP Modernization"
    assert client.get("/api/projects/UNKNOWN").status_code==404

def test_milestones_resources_dependencies_and_risks():
    assert client.get("/api/milestones").json()["count"]==5
    assert client.get("/api/milestones",params={"project_id":"PRJ-1001"}).json()["count"]==2
    assert client.get("/api/resources").json()["count"]==5
    assert client.get("/api/dependencies").json()["count"]==2
    assert client.get("/api/risks").json()["count"]==3

def test_portfolio_summary():
    s=client.get("/api/portfolio/summary").json()
    assert s["project_count"]==4
    assert s["total_budget_inr"]==31000000
    assert s["actual_cost_inr"]==15100000
    assert s["overdue_milestones"]==2
    assert s["blocked_dependencies"]==1

def test_portfolio_exceptions():
    result=client.get("/api/portfolio/exceptions").json()
    assert result["count"]>=5
    assert any("red_health" in x["flags"] for x in result["items"])
    assert any("overdue_milestone" in x["flags"] for x in result["items"])
