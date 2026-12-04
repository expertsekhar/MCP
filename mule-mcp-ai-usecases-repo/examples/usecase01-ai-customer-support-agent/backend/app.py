from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
ROOT=Path(__file__).resolve().parents[1]
tickets=json.loads((ROOT/"data/tickets.json").read_text())
customers=json.loads((ROOT/"data/customers.json").read_text())
app=FastAPI(title="AI Customer Support Agent API",version="1.0.0")
@app.get("/api/health")
def health(): return {"status":"ok","service":"customer-support"}
@app.get("/api/tickets")
def list_tickets(status:str|None=None,priority:str|None=None,customer_id:str|None=None):
 rows=tickets
 if status: rows=[x for x in rows if x["status"]==status]
 if priority: rows=[x for x in rows if x["priority"]==priority]
 if customer_id: rows=[x for x in rows if x["customer_id"]==customer_id]
 return {"count":len(rows),"items":rows}
@app.get("/api/tickets/{ticket_id}")
def get_ticket(ticket_id:str):
 item=next((x for x in tickets if x["ticket_id"]==ticket_id),None)
 if not item: raise HTTPException(404,"Ticket not found")
 customer=next((x for x in customers if x["customer_id"]==item["customer_id"]),None)
 return {"ticket":item,"customer":customer}
@app.get("/api/customers/{customer_id}/support-context")
def customer_context(customer_id:str):
 customer=next((x for x in customers if x["customer_id"]==customer_id),None)
 if not customer: raise HTTPException(404,"Customer not found")
 related=[x for x in tickets if x["customer_id"]==customer_id]
 return {"customer":customer,"ticket_count":len(related),"tickets":related}
@app.get("/api/support/summary")
def support_summary():
 active=[x for x in tickets if x["status"] in ("open","in_progress")]
 return {"total_tickets":len(tickets),"active_tickets":len(active),"critical_tickets":sum(x["priority"]=="critical" for x in active),"high_priority_tickets":sum(x["priority"]=="high" for x in active),"by_status":{s:sum(x["status"]==s for x in tickets) for s in ("open","in_progress","resolved")}}
@app.get("/api/support/exceptions")
def support_exceptions(): return {"items":[x for x in tickets if x["priority"] in ("high","critical") and x["status"]!="resolved"]}
