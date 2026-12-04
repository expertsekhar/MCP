"""Transport-neutral MCP facade; bind functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)

def _get(path,params=None):
    response=_client.get(path,params=params)
    response.raise_for_status()
    return response.json()

def list_opportunities(stage=None,owner=None):
    return _get("/api/opportunities",{"stage":stage,"owner":owner})

def get_opportunity(opportunity_id: str):
    return _get(f"/api/opportunities/{opportunity_id}")

def get_revenue_forecast():
    return _get("/api/forecast")

def get_stage_forecast():
    return _get("/api/forecast/stages")

def get_deal_risks():
    return _get("/api/deal-risks")

def get_sales_performance():
    return _get("/api/sales/performance")
