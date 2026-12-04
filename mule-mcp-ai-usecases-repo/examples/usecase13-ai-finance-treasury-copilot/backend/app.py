"""Read-only synthetic finance and treasury API."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, Query

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"finance_treasury.json").read_text(encoding="utf-8"))
app=FastAPI(title="AI Finance & Treasury API",version="1.0.0",
            description="Synthetic, illustrative and read-only finance data.")

@app.get("/api/health")
def health():
    return {"status":"ok","service":"finance-treasury","mode":"synthetic-read-only"}

@app.get("/api/receivables")
def receivables(status: Optional[str]=None):
    rows=DATA["receivables"]
    if status:
        rows=[r for r in rows if r["status"].lower()==status.lower()]
    return {"count":len(rows),"total_outstanding":sum(r["outstanding"] for r in rows),"items":rows}

@app.get("/api/payables")
def payables(status: Optional[str]=None):
    rows=DATA["payables"]
    if status:
        rows=[r for r in rows if r["status"].lower()==status.lower()]
    return {"count":len(rows),"total_payable":sum(r["amount"] for r in rows),"items":rows}

@app.get("/api/cashflow")
def cashflow():
    return DATA["cashflow"]

@app.get("/api/treasury/positions")
def treasury_positions():
    return {"count":len(DATA["treasury_positions"]),"total_available":sum(p["available_balance"] for p in DATA["treasury_positions"]),
            "currency":"INR","items":DATA["treasury_positions"]}

@app.get("/api/treasury/forecast")
def liquidity_forecast(period: Optional[str]=Query(default=None)):
    rows=DATA["liquidity_forecast"]
    if period:
        rows=[r for r in rows if r["period"]==period]
    return {"count":len(rows),"classification":"illustrative_forecast_not_bank_balance","items":rows}

@app.get("/api/finance/summary")
def finance_summary():
    ar=DATA["receivables"]
    ap=DATA["payables"]
    cf=DATA["cashflow"]
    return {"receivables_outstanding":sum(r["outstanding"] for r in ar),
            "overdue_receivables":sum(r["outstanding"] for r in ar if r["status"]=="overdue"),
            "disputed_receivables":sum(r["outstanding"] for r in ar if r["status"]=="disputed"),
            "payables_total":sum(p["amount"] for p in ap),
            "overdue_payables":sum(p["amount"] for p in ap if p["status"]=="overdue"),
            "forecast_closing_cash":cf["projected_closing_cash"],
            "currency":"INR","as_of":cf["as_of"],
            "cash_classification":cf["classification"]}

@app.get("/api/finance/exceptions")
def financial_exceptions():
    items=[]
    for r in DATA["receivables"]:
        if r["status"] in ("overdue","disputed"):
            items.append({"type":"receivable_"+r["status"],"reference":r["invoice_id"],"counterparty":r["customer"],"amount":r["outstanding"],"currency":r["currency"]})
    for p in DATA["payables"]:
        if p["status"]=="overdue":
            items.append({"type":"payable_overdue","reference":p["bill_id"],"counterparty":p["vendor"],"amount":p["amount"],"currency":p["currency"]})
    return {"count":len(items),"items":items}
