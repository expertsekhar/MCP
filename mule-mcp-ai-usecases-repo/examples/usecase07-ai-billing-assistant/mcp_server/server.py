"""Transport-neutral, read-only tool catalogue and dispatcher."""
import os
import httpx
API_BASE=os.getenv("BILLING_API_BASE","http://127.0.0.1:8000")
TOOLS=[
 {"name":"get_billing_summary","description":"Summarize receivables.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
 {"name":"list_invoices","description":"List invoices with optional filters.","inputSchema":{"type":"object","properties":{"status":{"type":"string"},"customer_id":{"type":"string"}},"additionalProperties":False}},
 {"name":"get_invoice","description":"Get an invoice by ID.","inputSchema":{"type":"object","properties":{"invoice_id":{"type":"string"}},"required":["invoice_id"],"additionalProperties":False}},
 {"name":"get_customer_account","description":"Get a billing account.","inputSchema":{"type":"object","properties":{"customer_id":{"type":"string"}},"required":["customer_id"],"additionalProperties":False}},
 {"name":"list_customer_payments","description":"List customer payment records.","inputSchema":{"type":"object","properties":{"customer_id":{"type":"string"}},"required":["customer_id"],"additionalProperties":False}},
 {"name":"get_billing_exceptions","description":"List overdue invoices and unapplied payments.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}}]
async def call_tool(name,arguments):
    routes={"get_billing_summary":("/api/billing/summary",{}),"list_invoices":("/api/invoices",{k:v for k,v in arguments.items() if k in {"status","customer_id"}}),"get_invoice":(f"/api/invoices/{arguments['invoice_id']}",{}),"get_customer_account":(f"/api/customers/{arguments['customer_id']}/account",{}),"list_customer_payments":(f"/api/customers/{arguments['customer_id']}/payments",{}),"get_billing_exceptions":("/api/billing/exceptions",{})}
    if name not in routes: raise ValueError(f"Unknown tool: {name}")
    path,params=routes[name]
    async with httpx.AsyncClient(base_url=API_BASE,timeout=10) as client:
        response=await client.get(path,params=params); response.raise_for_status(); return response.json()
