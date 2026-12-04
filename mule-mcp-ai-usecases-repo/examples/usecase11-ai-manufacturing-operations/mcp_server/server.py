"""Transport-neutral MCP facade; bind functions to MCP SDK handlers in deployment."""
from fastapi.testclient import TestClient
from backend.app import app
_client = TestClient(app)

def _get(path, params=None):
    response = _client.get(path, params=params)
    response.raise_for_status()
    return response.json()

def list_production_lines():
    return _get("/api/production/lines")

def get_production_line(line_id: str):
    return _get(f"/api/production/lines/{line_id}")

def list_work_orders(status=None):
    return _get("/api/work-orders", {"status": status})

def get_work_order(work_order_id: str):
    return _get(f"/api/work-orders/{work_order_id}")

def list_downtime(line_id=None, status=None):
    return _get("/api/downtime", {"line_id": line_id, "status": status})

def list_quality_defects(severity=None):
    return _get("/api/quality/defects", {"severity": severity})

def get_oee_snapshot(line_id=None):
    return _get("/api/oee", {"line_id": line_id})

def get_manufacturing_exceptions():
    return _get("/api/manufacturing/exceptions")
