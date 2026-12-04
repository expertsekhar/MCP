"""Transport-neutral MCP facade; bind these callables to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)
def _get(path,params=None):
    r=_client.get(path,params=params); r.raise_for_status(); return r.json()
def list_campaigns(channel=None): return _get("/api/campaigns",{"channel":channel})
def get_campaign(campaign_id:str): return _get(f"/api/campaigns/{campaign_id}")
def list_leads(status=None,campaign_id=None): return _get("/api/leads",{"status":status,"campaign_id":campaign_id})
def get_lead(lead_id:str): return _get(f"/api/leads/{lead_id}")
def list_customer_segments(): return _get("/api/segments")
def list_opportunities(campaign_id=None): return _get("/api/opportunities",{"campaign_id":campaign_id})
def get_sales_performance(): return _get("/api/sales/performance")
def get_campaign_roi(): return _get("/api/marketing/roi")
def get_marketing_exceptions(): return _get("/api/marketing/exceptions")
