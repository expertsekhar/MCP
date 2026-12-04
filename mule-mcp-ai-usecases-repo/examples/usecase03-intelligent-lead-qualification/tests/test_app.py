from fastapi.testclient import TestClient
from backend.app import app
from mcp_server.tools import TOOLS
client=TestClient(app)
def test_scoring_bands():
 assert client.get("/api/leads/LEAD-1001/qualification").json()["score"]==90
 assert client.get("/api/leads/LEAD-1001/qualification").json()["band"]=="HOT"
 assert client.get("/api/leads/LEAD-1002/qualification").json()["band"]=="WARM"
 assert client.get("/api/leads/LEAD-1003/qualification").json()["band"]=="COLD"
def test_lead_details_and_filter():
 assert client.get("/api/leads").json()["count"]==4
 assert client.get("/api/leads?band=HOT").json()["count"]==2
 assert client.get("/api/leads/LEAD-1004").json()["lead"]["company"]=="Fabrikam Systems"
def test_engagement_and_enrichment():
 assert client.get("/api/campaign-engagement/LEAD-1001").json()["email_clicks"]==2
 assert client.get("/api/enrichment/search?q=energy").json()["count"]==1
def test_not_found_and_tool_registry():
 assert client.get("/api/leads/UNKNOWN").status_code==404
 assert TOOLS["qualify_lead"]("LEAD-1001")["score"]==90
