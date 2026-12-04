"""Read-only synthetic ITSM API."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"itsm.json").read_text(encoding="utf-8"))
app=FastAPI(title="AI ITSM API",version="1.0.0",description="Synthetic read-only IT service management data.")

def _find(collection,key,value):
    row=next((x for x in DATA[collection] if x[key]==value),None)
    if row is None:
        raise HTTPException(status_code=404,detail="Record not found")
    return row

@app.get("/api/health")
def health():
    return {"status":"ok","service":"itsm-assistant","mode":"synthetic-read-only"}

@app.get("/api/incidents")
def list_incidents(status: Optional[str]=None,priority: Optional[str]=None):
    rows=DATA["incidents"]
    if status:
        rows=[x for x in rows if x["status"].lower()==status.lower()]
    if priority:
        rows=[x for x in rows if x["priority"].lower()==priority.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/incidents/{incident_id}")
def get_incident(incident_id: str):
    return _find("incidents","incident_id",incident_id)

@app.get("/api/service-requests")
def list_service_requests(status: Optional[str]=None):
    rows=DATA["service_requests"]
    if status:
        rows=[x for x in rows if x["status"].lower()==status.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/changes")
def list_changes(status: Optional[str]=None):
    rows=DATA["changes"]
    if status:
        rows=[x for x in rows if x["status"].lower()==status.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/sla/summary")
def sla_summary():
    open_rows=[x for x in DATA["incidents"] if x["status"] not in ("resolved","closed")]
    breached=[x for x in open_rows if x["elapsed_hours"]>x["sla_target_hours"]]
    return {"open_incidents":len(open_rows),"breached_incidents":len(breached),
            "breached_ids":[x["incident_id"] for x in breached],
            "at_risk_ids":[x["incident_id"] for x in open_rows if x["elapsed_hours"]>=0.8*x["sla_target_hours"] and x not in breached]}

@app.get("/api/knowledge")
def search_knowledge(q: Optional[str]=None):
    rows=DATA["knowledge"]
    if q:
        terms=[term for term in q.lower().split() if term]
        rows=[x for x in rows if all(term in (x["title"]+" "+x["category"]+" "+x["summary"]+" "+" ".join(x["keywords"])).lower() for term in terms)]
    return {"count":len(rows),"items":rows}

@app.get("/api/operations/summary")
def operations_summary():
    incidents=DATA["incidents"]
    return {"incident_count":len(incidents),
            "open_incidents":sum(x["status"] not in ("resolved","closed") for x in incidents),
            "priority_1_open":sum(x["priority"]=="P1" and x["status"] not in ("resolved","closed") for x in incidents),
            "service_request_count":len(DATA["service_requests"]),
            "pending_requests":sum(x["status"] not in ("completed","closed") for x in DATA["service_requests"]),
            "scheduled_or_review_changes":sum(x["status"] in ("scheduled","under_review","approved") for x in DATA["changes"])}
