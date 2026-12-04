"""Read-only synthetic enterprise risk and compliance API."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI,HTTPException

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"governance.json").read_text(encoding="utf-8"))
app=FastAPI(title="Enterprise Risk & Compliance API",version="1.0.0",
 description="Synthetic risk register, control, evidence and audit finding data.")

def filtered(rows,key,value):
    return [x for x in rows if not value or x[key].lower()==value.lower()]

@app.get("/api/health")
def health():
    return {"status":"ok","service":"enterprise-risk-compliance","mode":"synthetic-read-only"}

@app.get("/api/risks")
def list_risks(status:Optional[str]=None,rating:Optional[str]=None):
    rows=filtered(DATA["risks"],"status",status)
    rows=filtered(rows,"rating",rating)
    return {"count":len(rows),"items":rows}

@app.get("/api/risks/{risk_id}")
def get_risk(risk_id:str):
    item=next((x for x in DATA["risks"] if x["risk_id"]==risk_id),None)
    if item is None: raise HTTPException(status_code=404,detail="Risk not found")
    return item

@app.get("/api/controls")
def list_controls(status:Optional[str]=None):
    rows=filtered(DATA["controls"],"status",status)
    return {"count":len(rows),"items":rows}

@app.get("/api/controls/{control_id}")
def get_control(control_id:str):
    item=next((x for x in DATA["controls"] if x["control_id"]==control_id),None)
    if item is None: raise HTTPException(status_code=404,detail="Control not found")
    return item

@app.get("/api/evidence")
def list_evidence(control_id:Optional[str]=None):
    rows=[x for x in DATA["evidence"] if not control_id or x["control_id"]==control_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/audit/findings")
def list_findings(status:Optional[str]=None):
    rows=filtered(DATA["findings"],"status",status)
    return {"count":len(rows),"items":rows}

@app.get("/api/compliance/summary")
def compliance_summary():
    return {
      "as_of":DATA["as_of"],
      "risk_count":len(DATA["risks"]),
      "risks_by_rating":{r:sum(x["rating"]==r for x in DATA["risks"]) for r in ("high","medium","low")},
      "control_count":len(DATA["controls"]),
      "controls_by_status":{s:sum(x["status"]==s for x in DATA["controls"]) for s in ("effective","needs_review","ineffective")},
      "evidence_missing":sum(x["status"]=="missing" for x in DATA["evidence"]),
      "evidence_needs_validation":sum(x["status"]=="needs_validation" for x in DATA["evidence"]),
      "open_findings":sum(x["status"]!="closed" for x in DATA["findings"])
    }

@app.get("/api/remediation/overdue")
def overdue_remediation():
    # Fixed reference date is the dataset's as_of date for reproducibility.
    items=[x for x in DATA["findings"] if x["status"]!="closed" and x["due_date"]<DATA["as_of"]]
    return {"as_of":DATA["as_of"],"count":len(items),"items":items,
            "method":"date comparison against synthetic dataset as_of date"}
