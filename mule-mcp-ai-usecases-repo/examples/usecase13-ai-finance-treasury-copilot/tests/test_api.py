from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_summary():
    assert client.get("/api/health").json()["status"]=="ok"
    summary=client.get("/api/finance/summary").json()
    assert summary["receivables_outstanding"]==370000
    assert summary["overdue_payables"]==90000

def test_receivables_filters():
    result=client.get("/api/receivables",params={"status":"overdue"}).json()
    assert result["count"]==1
    assert result["total_outstanding"]==100000

def test_payables_and_cashflow():
    assert client.get("/api/payables").json()["total_payable"]==290000
    cash=client.get("/api/cashflow").json()
    assert cash["projected_closing_cash"]==580000
    assert cash["classification"]=="illustrative_forecast_not_bank_balance"

def test_treasury_positions_and_forecast():
    positions=client.get("/api/treasury/positions").json()
    assert positions["total_available"]==500000
    forecast=client.get("/api/treasury/forecast").json()
    assert forecast["count"]==3
    assert client.get("/api/treasury/forecast",params={"period":"2027-01"}).json()["count"]==1

def test_financial_exceptions():
    result=client.get("/api/finance/exceptions").json()
    assert result["count"]==3
    assert {x["type"] for x in result["items"]}=={"receivable_overdue","receivable_disputed","payable_overdue"}
