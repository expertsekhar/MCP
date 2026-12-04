from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
DATA: dict[str, Any] = json.loads((Path(__file__).resolve().parents[1] / "data" / "finance.json").read_text(encoding="utf-8"))
app=FastAPI(title="AI Finance Assistant API",version="1.0.0",description="Read-only synthetic finance API")

@app.get("/api/health")
def health(): return {"status":"ok","service":"ai-finance-assistant"}

@app.get("/api/customers")
def customers(): return DATA["customers"]

@app.get("/api/invoices")
def invoices(status: str|None=None, customer_id: str|None=None):
    rows=DATA["invoices"]
    if status: rows=[x for x in rows if x["status"]==status.lower()]
    if customer_id: rows=[x for x in rows if x["customer_id"]==customer_id]
    return rows

@app.get("/api/invoices/{invoice_id}")
def invoice(invoice_id: str):
    row=next((x for x in DATA["invoices"] if x["invoice_id"]==invoice_id),None)
    if row is None: raise HTTPException(404,"Invoice not found")
    return row

@app.get("/api/customers/{customer_id}/payments")
def payments(customer_id: str):
    if not any(x["customer_id"]==customer_id for x in DATA["customers"]): raise HTTPException(404,"Customer not found")
    return [x for x in DATA["payments"] if x["customer_id"]==customer_id]

@app.get("/api/finance/receivables-ageing")
def ageing():
    buckets={"current":0,"1_30_days":0,"31_60_days":0,"over_60_days":0}
    for x in DATA["invoices"]:
        if x["status"]=="paid": continue
        key=x["age_bucket"]
        if key in buckets: buckets[key]+=x["outstanding"]
    return {"buckets":buckets,"total_outstanding":sum(buckets.values()),"currency":"INR"}

@app.get("/api/finance/summary")
def summary():
    inv=DATA["invoices"]; pay=DATA["payments"]
    return {"invoice_count":len(inv),"total_invoiced":sum(x["amount"] for x in inv),
      "total_outstanding":sum(x["outstanding"] for x in inv),
      "overdue_outstanding":sum(x["outstanding"] for x in inv if x["status"]=="overdue"),
      "payments_received":sum(x["amount"] for x in pay if x["status"]=="received"),
      "unapplied_receipts":sum(x["amount"] for x in pay if x["status"]=="unapplied"),"currency":"INR"}

@app.get("/api/finance/cashflow")
def cashflow():
    return DATA["cashflow"]

@app.get("/api/finance/exceptions")
def exceptions():
    return {"overdue_invoices":[x for x in DATA["invoices"] if x["status"]=="overdue"],
      "disputed_invoices":[x for x in DATA["invoices"] if x["status"]=="disputed"],
      "unapplied_receipts":[x for x in DATA["payments"] if x["status"]=="unapplied"]}
