"""Transport-neutral MCP facade; bind these functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)
def _get(path,params=None):
    r=_client.get(path,params=params); r.raise_for_status(); return r.json()
def list_projects(status=None,health=None):
    return _get("/api/projects",{"status":status,"health":health})
def get_project(project_id:str):
    return _get(f"/api/projects/{project_id}")
def list_milestones(project_id=None):
    return _get("/api/milestones",{"project_id":project_id})
def list_resource_allocations(project_id=None):
    return _get("/api/resources",{"project_id":project_id})
def list_dependencies(project_id=None):
    return _get("/api/dependencies",{"project_id":project_id})
def list_delivery_risks(project_id=None):
    return _get("/api/risks",{"project_id":project_id})
def get_portfolio_summary():
    return _get("/api/portfolio/summary")
def get_portfolio_exceptions():
    return _get("/api/portfolio/exceptions")
