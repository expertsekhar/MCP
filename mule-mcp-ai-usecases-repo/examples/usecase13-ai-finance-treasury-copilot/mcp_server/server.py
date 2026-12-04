"""Transport-neutral MCP facade. Bind functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)

def _get(path,params=None):
    response=_client.get(path,params=params)
    response.raise_for_status()
    return response.json()

def get_finance_summary():
    return _get("/api/finance/summary")

def list_receivables(status=None):
    return _get("/api/receivables",{"status":status})

def list_payables(status=None):
    return _get("/api/payables",{"status":status})

def get_cashflow_snapshot():
    return _get("/api/cashflow")

def get_treasury_positions():
    return _get("/api/treasury/positions")

def get_liquidity_forecast():
    return _get("/api/treasury/forecast")

def get_financial_exceptions():
    return _get("/api/finance/exceptions")
