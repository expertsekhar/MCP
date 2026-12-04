from fastapi.testclient import TestClient
from backend.app import app
from mcp_server.tools import TOOLS
client=TestClient(app)
def test_accounts_and_details():
 assert client.get("/api/accounts").json()["count"]==3
 assert client.get("/api/accounts/ACC-1001").json()["account"]["name"]=="Acme Industries"
def test_opportunities_and_filters():
 assert client.get("/api/opportunities").json()["count"]==3
 assert client.get("/api/opportunities?stage=negotiation").json()["count"]==1
 assert client.get("/api/opportunities/OPP-2001").json()["amount"]==750000
def test_forecast_math():
 f=client.get("/api/forecast").json()
 assert f["gross_pipeline"]==1870000
 assert f["weighted_pipeline"]==1122500
def test_campaigns_and_not_found():
 assert client.get("/api/campaigns").json()["count"]==2
 assert client.get("/api/opportunities/NOPE").status_code==404
 assert TOOLS["get_sales_forecast"]()["weighted_pipeline"]==1122500
