def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_customer_list(client):
    response = client.get("/api/customers")
    assert response.status_code == 200
    assert len(response.json()) >= 1

def test_customer_details(client):
    response = client.get("/api/customers/C1001")
    assert response.status_code == 200
    assert response.json()["id"] == "C1001"

def test_customer_insights(client):
    response = client.get("/api/customers/C1001/insights")
    assert response.status_code == 200
    assert "risk_flags" in response.json()

def test_unknown_customer(client):
    response = client.get("/api/customers/UNKNOWN")
    assert response.status_code == 404
