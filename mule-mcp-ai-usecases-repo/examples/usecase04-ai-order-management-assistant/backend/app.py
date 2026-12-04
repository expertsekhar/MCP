from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
ROOT=Path(__file__).resolve().parents[1]
orders=json.loads((ROOT/"data/orders.json").read_text())
shipments=json.loads((ROOT/"data/shipments.json").read_text())
app=FastAPI(title="AI Order Management API",version="1.0.0")
def find_order(order_id):
 row=next((x for x in orders if x["order_id"]==order_id),None)
 if row is None: raise HTTPException(404,"Order not found")
 return row
@app.get("/api/health")
def health(): return {"status":"ok","service":"order-management"}
@app.get("/api/orders")
def list_orders(status:str|None=None):
 rows=orders if not status else [x for x in orders if x["status"]==status.lower()]
 return {"count":len(rows),"items":rows}
# Register the static summary route before the dynamic order-id route.
@app.get("/api/orders/summary")
def get_order_summary():
 counts={}
 for x in orders: counts[x["status"]]=counts.get(x["status"],0)+1
 return {"order_count":len(orders),"total_order_value":sum(x["total_amount"] for x in orders),"currency":"INR","status_counts":counts,"shipment_exceptions":sum(1 for s in shipments if s["status"]=="exception")}
@app.get("/api/orders/{order_id}")
def get_order(order_id:str): return find_order(order_id)
@app.get("/api/orders/{order_id}/status")
def get_order_status(order_id:str):
 x=find_order(order_id)
 return {"order_id":order_id,"status":x["status"],"expected_delivery":x["expected_delivery"]}
@app.get("/api/orders/{order_id}/tracking")
def get_shipment_tracking(order_id:str):
 x=find_order(order_id)
 if not x["shipment_id"]: raise HTTPException(404,"Shipment not yet assigned")
 s=next((s for s in shipments if s["shipment_id"]==x["shipment_id"]),None)
 if not s: raise HTTPException(404,"Shipment tracking not found")
 return s
