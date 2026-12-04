from fastapi.testclient import TestClient
from backend.app import app
client = TestClient(app)

def test_health_and_lines():
    assert client.get("/api/health").json()["status"] == "ok"
    assert client.get("/api/production/lines").json()["count"] == 3

def test_work_orders_filters_and_detail():
    assert client.get("/api/work-orders", params={"status":"at_risk"}).json()["count"] == 1
    assert client.get("/api/work-orders/WO-7001").json()["line_id"] == "LINE-01"

def test_downtime_and_quality_filters():
    assert client.get("/api/downtime", params={"status":"open"}).json()["count"] == 1
    assert client.get("/api/quality/defects", params={"severity":"critical"}).json()["count"] == 1

def test_oee_is_bounded():
    result = client.get("/api/oee").json()
    assert result["count"] == 3
    for line in result["items"]:
        assert 0 <= line["oee"] <= 1
        assert 0 <= line["availability"] <= 1
        assert 0 <= line["quality"] <= 1

def test_manufacturing_exceptions_and_not_found():
    assert client.get("/api/manufacturing/exceptions").json()["count"] >= 3
    assert client.get("/api/production/lines/UNKNOWN").status_code == 404
