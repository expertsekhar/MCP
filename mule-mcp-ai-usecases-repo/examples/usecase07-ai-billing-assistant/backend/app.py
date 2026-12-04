from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "billing.json"
DATA: dict[str, Any] = json.loads(DATA_PATH.read_text(encoding="utf-8"))
app = FastAPI(title="AI Billing Assistant API", version="1.0.0", description="Read-only synthetic billing API.")
@app.get("/api/health")
def health(): return {"status":"ok","service":"ai-billing-assistant"}
@app.get("/api/customers")
def customers(): return DATA["customers"]
@app.get("/api/customers/{customer_id}/account")
def account(customer_id: str):
    item=next((x for x in DATA["customers"] if x["customer_id"]==customer_id),None)
    if not item: raise HTTPException(404,"Customer account not found")
    return item
@app.get("/api/invoices")
def invoices(status: str|None=None, customer_id: str|None=None):
    rows=DATA["invoices"]
    if status: rows=[x for x in rows if x["status"]==status.lower()]
    if customer_id: rows=[x for x in rows if x["customer_id"]==customer_id]
    return rows
@app.get("/api/invoices/{invoice_id}")
def invoice(invoice_id: str):
    item=next((x for x in DATA["invoices"] if x["invoice_id"]==invoice_id),None)
    if not item: raise HTTPException(404,"Invoice not found")
    return item
@app.get("/api/customers/{customer_id}/payments")
def payments(customer_id: str):
    if not any(x["customer_id"]==customer_id for x in DATA["customers"]): raise HTTPException(404,"Customer account not found")
    return [x for x in DATA["payments"] if x["customer_id"]==customer_id]
@app.get("/api/billing/summary")
def summary():
    rows=DATA["invoices"]; overdue=[x for x in rows if x["status"]=="overdue"]
    return {"invoice_count":len(rows),"total_invoiced":sum(x["total_amount"] for x in rows),"total_outstanding":sum(x["amount_due"] for x in rows),"overdue_invoice_count":len(overdue),"overdue_amount":sum(x["amount_due"] for x in overdue),"currency":"INR"}
@app.get("/api/billing/exceptions")
def exceptions():
    return {"overdue_invoices":[x for x in DATA["invoices"] if x["status"]=="overdue"],"unapplied_payments":[x for x in DATA["payments"] if x["status"]=="unapplied"]}
