"""Transport-neutral, read-only finance tool catalogue and dispatcher."""
import os
import httpx
API_BASE=os.getenv("FINANCE_API_BASE","http://127.0.0.1:8000")
TOOLS=[
 {"name":"get_finance_summary","description":"Summarize invoices, outstanding receivables and receipts.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
 {"name":"list_invoices","description":"List invoices with optional status and customer filters.","inputSchema":{"type":"object","properties":{"status":{"type":"string"},"customer_id":{"type":"string"}},"additionalProperties":False}},
 {"name":"get_invoice","description":"Retrieve invoice details by invoice ID.","inputSchema":{"type":"object","properties":{"invoice_id":{"type":"string"}},"required":["invoice_id"],"additionalProperties":False}},
 {"name":"get_receivables_ageing","description":"Return outstanding receivables by ageing bucket.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
 {"name":"list_customer_payments","description":"List payment records for a customer.","inputSchema":{"type":"object","properties":{"customer_id":{"type":"string"}},"required":["customer_id"],"additionalProperties":False}},
 {"name":"get_cashflow_snapshot","description":"Return the illustrative cash-flow forecast snapshot.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}},
 {"name":"get_finance_exceptions","description":"List overdue/disputed invoices and unapplied receipts.","inputSchema":{"type":"object","properties":{},"additionalProperties":False}}]
async def call_tool(name,arguments):
    routes={"get_finance_summary":("/api/finance/summary",{}),"list_invoices":("/api/invoices",{k:v for k,v in arguments.items() if k in {"status","customer_id"}}),
      "get_invoice":(f"/api/invoices/{arguments['invoice_id']}",{}),"get_receivables_ageing":("/api/finance/receivables-ageing",{}),
      "list_customer_payments":(f"/api/customers/{arguments['customer_id']}/payments",{}),
      "get_cashflow_snapshot":("/api/finance/cashflow",{}),"get_finance_exceptions":("/api/finance/exceptions",{})}
    if name not in routes: raise ValueError(f"Unknown tool: {name}")
    path,params=routes[name]
    async with httpx.AsyncClient(base_url=API_BASE,timeout=10) as client:
        response=await client.get(path,params=params); response.raise_for_status(); return response.json()
