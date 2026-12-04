"""Transport-neutral MCP facade; bind these functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)
def _get(path,params=None):
    r=_client.get(path,params=params); r.raise_for_status(); return r.json()
def list_risks(status=None,rating=None):
    return _get("/api/risks",{"status":status,"rating":rating})
def get_risk(risk_id:str):
    return _get(f"/api/risks/{risk_id}")
def list_controls(status=None):
    return _get("/api/controls",{"status":status})
def get_control(control_id:str):
    return _get(f"/api/controls/{control_id}")
def list_compliance_evidence(control_id=None):
    return _get("/api/evidence",{"control_id":control_id})
def list_audit_findings(status=None):
    return _get("/api/audit/findings",{"status":status})
def get_compliance_summary():
    return _get("/api/compliance/summary")
def get_overdue_remediation():
    return _get("/api/remediation/overdue")
