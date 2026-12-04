"""Transport-neutral MCP facade; bind functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)

def _get(path,params=None):
    response=_client.get(path,params=params)
    response.raise_for_status()
    return response.json()

def list_incidents(status=None,priority=None):
    return _get("/api/incidents",{"status":status,"priority":priority})

def get_incident(incident_id: str):
    return _get(f"/api/incidents/{incident_id}")

def list_service_requests(status=None):
    return _get("/api/service-requests",{"status":status})

def list_changes(status=None):
    return _get("/api/changes",{"status":status})

def get_sla_summary():
    return _get("/api/sla/summary")

def search_knowledge(query: str):
    return _get("/api/knowledge",{"q":query})

def get_operations_summary():
    return _get("/api/operations/summary")
