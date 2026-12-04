"""Transport-neutral MCP tool facade.

Map these functions to MCP SDK @tool handlers in the deployment adapter.
No MCP SDK transport is started by this module.
"""
from fastapi.testclient import TestClient
from backend.app import app

_client = TestClient(app)

def _get(path, params=None):
    response = _client.get(path, params=params)
    response.raise_for_status()
    return response.json()

def list_contracts(status=None, contract_type=None):
    return _get("/api/contracts", {"status": status, "contract_type": contract_type})

def get_contract(contract_id: str):
    return _get(f"/api/contracts/{contract_id}")

def search_contract_clauses(query: str, contract_id=None):
    return _get("/api/clauses/search", {"q": query, "contract_id": contract_id})

def list_obligations(status=None, owner=None):
    return _get("/api/obligations", {"status": status, "owner": owner})

def get_renewal_calendar(days_ahead: int = 180):
    return _get("/api/renewals", {"days_ahead": days_ahead})

def get_contract_risk_summary():
    return _get("/api/contracts/risks/summary")
