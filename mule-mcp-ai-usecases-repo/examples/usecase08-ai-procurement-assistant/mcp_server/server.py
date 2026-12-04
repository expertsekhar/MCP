"""Transport-neutral read-only procurement tool catalogue and dispatcher."""
import os
import httpx
API_BASE=os.getenv("PROCUREMENT_API_BASE","http://127.0.0.1:8000")
TOOLS=[
 {"name":"list_suppliers","description":"List approved supplier profiles.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
 {"name":"get_supplier","description":"Retrieve a supplier profile by ID.","inputSchema":{"type":"object","properties":{"supplier_id":{"type":"string"}},"required":["supplier_id"],"additionalProperties":False}},
 {"name":"list_requisitions","description":"List requisitions with optional status/requester filters.","inputSchema":{"type":"object","properties":{"status":{"type":"string"},"requester":{"type":"string"}},"additionalProperties":False}},
 {"name":"list_purchase_orders","description":"List purchase orders with optional status/supplier filters.","inputSchema":{"type":"object","properties":{"status":{"type":"string"},"supplier_id":{"type":"string"}},"additionalProperties":False}},
 {"name":"get_purchase_order","description":"Retrieve a purchase order by ID.","inputSchema":{"type":"object","properties":{"po_id":{"type":"string"}},"required":["po_id"],"additionalProperties":False}},
 {"name":"get_procurement_summary","description":"Summarize PO value and procurement workload.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
 {"name":"get_procurement_exceptions","description":"List late orders, pending approvals and budget variances.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}}]
async def call_tool(name,arguments):
    routes={"list_suppliers":("/api/suppliers",{}),"get_supplier":(f"/api/suppliers/{arguments['supplier_id']}",{}),
      "list_requisitions":("/api/requisitions",{k:v for k,v in arguments.items() if k in {"status","requester"}}),
      "list_purchase_orders":("/api/purchase-orders",{k:v for k,v in arguments.items() if k in {"status","supplier_id"}}),
      "get_purchase_order":(f"/api/purchase-orders/{arguments['po_id']}",{}),
      "get_procurement_summary":("/api/procurement/summary",{}),"get_procurement_exceptions":("/api/procurement/exceptions",{})}
    if name not in routes: raise ValueError(f"Unknown tool: {name}")
    path,params=routes[name]
    async with httpx.AsyncClient(base_url=API_BASE,timeout=10) as client:
        response=await client.get(path,params=params); response.raise_for_status(); return response.json()
