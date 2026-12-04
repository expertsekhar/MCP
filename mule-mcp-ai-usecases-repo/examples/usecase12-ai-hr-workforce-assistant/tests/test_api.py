from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_employee_directory():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/employees").json()["count"]==4
    assert client.get("/api/employees/EMP-1001").json()["department"]=="Engineering"

def test_department_filter_and_summary():
    assert client.get("/api/employees",params={"department":"Engineering"}).json()["count"]==2
    assert client.get("/api/workforce/summary").json()["employee_count"]==4

def test_leave_balance_and_unknown_employee():
    assert client.get("/api/leave-balances",params={"employee_id":"EMP-1002"}).json()["items"][0]["annual_leave_days"]==9
    assert client.get("/api/leave-balances",params={"employee_id":"UNKNOWN"}).status_code==404

def test_skills_training_and_policies():
    assert client.get("/api/skills",params={"skill":"Python"}).json()["count"]==2
    assert client.get("/api/training",params={"employee_id":"EMP-1001"}).json()["count"]==2
    assert client.get("/api/policies",params={"q":"leave"}).json()["count"]==1

def test_policy_not_found():
    assert client.get("/api/policies/UNKNOWN").status_code==404
