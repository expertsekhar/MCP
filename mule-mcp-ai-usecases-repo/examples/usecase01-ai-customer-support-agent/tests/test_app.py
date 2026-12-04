from fastapi.testclient import TestClient
from backend.app import app
from mcp_server.tools import TOOLS
client=TestClient(app)
def test_health_summary():
 assert client.get("/api/health").json()["status"]=="ok"
 s=client.get("/api/support/summary").json()
 assert s["total_tickets"]==4 and s["active_tickets"]==3 and s["critical_tickets"]==1
def test_ticket_context():
 r=client.get("/api/tickets/TCK-1001")
 assert r.status_code==200 and r.json()["customer"]["name"]=="Acme Industries"
 assert client.get("/api/customers/CUS-1001/support-context").json()["ticket_count"]==2
def test_filters_exceptions():
 assert client.get("/api/tickets?priority=critical").json()["count"]==1
 assert len(client.get("/api/support/exceptions").json()["items"])==2
def test_not_found_tools():
 assert client.get("/api/tickets/UNKNOWN").status_code==404
 assert TOOLS["get_support_summary"]()["total_tickets"]==4
