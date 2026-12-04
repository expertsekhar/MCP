from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
ROOT=Path(__file__).resolve().parents[1]
def load(name): return json.loads((ROOT/"data"/name).read_text())
suppliers=load("suppliers.json"); inventory=load("inventory.json"); shipments=load("shipments.json"); purchase_orders=load("purchase_orders.json")
app=FastAPI(title="AI Supply Chain Visibility API",version="1.0.0")
def by_id(rows,key,value,label):
 row=next((x for x in rows if x[key]==value),None)
 if row is None: raise HTTPException(404,f"{label} not found")
 return row
@app.get("/api/health")
def health(): return {"status":"ok","service":"supply-chain-visibility"}
@app.get("/api/suppliers")
def list_suppliers(): return {"count":len(suppliers),"items":suppliers}
@app.get("/api/suppliers/{supplier_id}")
def get_supplier(supplier_id:str): return by_id(suppliers,"supplier_id",supplier_id,"Supplier")
@app.get("/api/inventory")
def get_inventory(sku:str|None=None):
 rows=inventory if not sku else [x for x in inventory if x["sku"]==sku]
 return {"count":len(rows),"items":rows}
@app.get("/api/shipments")
def list_shipments(status:str|None=None):
 rows=shipments if not status else [x for x in shipments if x["status"]==status.lower()]
 return {"count":len(rows),"items":rows}
@app.get("/api/shipments/{shipment_id}")
def get_shipment(shipment_id:str): return by_id(shipments,"shipment_id",shipment_id,"Shipment")
@app.get("/api/purchase-orders")
def list_purchase_orders(status:str|None=None):
 rows=purchase_orders if not status else [x for x in purchase_orders if x["status"]==status.lower()]
 return {"count":len(rows),"items":rows}
@app.get("/api/exceptions")
def get_supply_chain_exceptions():
 low_stock=[{"type":"LOW_STOCK","sku":x["sku"],"available_qty":x["available_qty"],"reorder_point":x["reorder_point"]} for x in inventory if x["available_qty"]<x["reorder_point"]]
 delayed=[{"type":"SHIPMENT_DELAY","shipment_id":x["shipment_id"],"po_id":x["po_id"],"eta":x["eta"]} for x in shipments if x["status"] in ("delayed","exception")]
 at_risk=[{"type":"PO_AT_RISK","po_id":x["po_id"],"supplier_id":x["supplier_id"]} for x in purchase_orders if x["status"]=="at_risk"]
 items=low_stock+delayed+at_risk
 return {"count":len(items),"items":items}
