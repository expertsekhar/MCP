"""Transport-neutral MCP facade. Bind these functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)

def _get(path,params=None):
    response=_client.get(path,params=params)
    response.raise_for_status()
    return response.json()

def list_employees(department=None):
    return _get("/api/employees",{"department":department})

def get_employee(employee_id: str):
    return _get(f"/api/employees/{employee_id}")

def get_leave_balance(employee_id: str):
    result=_get("/api/leave-balances",{"employee_id":employee_id})
    return result["items"][0] if result["items"] else None

def get_workforce_summary(department=None):
    return _get("/api/workforce/summary",{"department":department})

def search_skills(skill: str,department=None):
    return _get("/api/skills",{"skill":skill,"department":department})

def list_training_records(employee_id=None):
    return _get("/api/training",{"employee_id":employee_id})

def search_hr_policies(query: str):
    return _get("/api/policies",{"q":query})
