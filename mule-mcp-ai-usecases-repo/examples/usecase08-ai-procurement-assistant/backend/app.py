from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from fastapi import FastAPI, HTTPException
DATA: dict[str, Any] = json.loads((Path(__file__).resolve().parents[1] / "data" / "procurement.json").read_text(encoding="utf-8"))
app = FastAPI(title="AI Procurement Assistant API", version="1.0.0", description="Read-only synthetic procurement API")

@app.get("/api/health")
def health(): return {"status":"ok","service":"ai-procurement-assistant"}

@app.get("/api/suppliers")
def suppliers(): return DATA["suppliers"]

@app.get("/api/suppliers/{supplier_id}")
def supplier(supplier_id: str):
    row=next((x for x in DATA["suppliers"] if x["supplier_id"]==supplier_id),None)
    if row is None: raise HTTPException(404,"Supplier not found")
    return row

@app.get("/api/requisitions")
def requisitions(status: str|None=None, requester: str|None=None):
    rows=DATA["requisitions"]
    if status: rows=[x for x in rows if x["status"]==status.lower()]
    if requester: rows=[x for x in rows if x["requester"]==requester]
    return rows

@app.get("/api/purchase-orders")
def purchase_orders(status: str|None=None, supplier_id: str|None=None):
    rows=DATA["purchase_orders"]
    if status: rows=[x for x in rows if x["status"]==status.lower()]
    if supplier_id: rows=[x for x in rows if x["supplier_id"]==supplier_id]
    return rows

@app.get("/api/purchase-orders/{po_id}")
def purchase_order(po_id: str):
    row=next((x for x in DATA["purchase_orders"] if x["po_id"]==po_id),None)
    if row is None: raise HTTPException(404,"Purchase order not found")
    return row

@app.get("/api/procurement/summary")
def summary():
    orders=DATA["purchase_orders"]
    return {"purchase_order_count":len(orders),"total_order_value":sum(x["amount"] for x in orders),
            "awaiting_approval_value":sum(x["amount"] for x in orders if x["status"]=="awaiting_approval"),
            "at_risk_value":sum(x["amount"] for x in orders if x["status"]=="at_risk"),
            "open_requisition_count":sum(1 for x in DATA["requisitions"] if x["status"] not in {"converted","rejected"}),
            "currency":"INR"}

@app.get("/api/procurement/exceptions")
def exceptions():
    return {"late_orders":[x for x in DATA["purchase_orders"] if x["delivery_status"]=="late"],
            "awaiting_approval":[x for x in DATA["purchase_orders"] if x["status"]=="awaiting_approval"],
            "budget_variances":[x for x in DATA["purchase_orders"] if x["budget_variance"]>0]}
