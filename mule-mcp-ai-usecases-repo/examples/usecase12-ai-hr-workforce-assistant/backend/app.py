"""Read-only workforce and HR demo API. Uses synthetic data only."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException, Query

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"workforce.json").read_text(encoding="utf-8"))
app=FastAPI(title="AI HR & Workforce API",version="1.0.0",
            description="Synthetic, read-only workforce information and policy discovery.")

def _employee(employee_id: str):
    row=next((e for e in DATA["employees"] if e["employee_id"]==employee_id),None)
    if row is None:
        raise HTTPException(status_code=404,detail="Employee not found")
    return row

@app.get("/api/health")
def health():
    return {"status":"ok","service":"hr-workforce","mode":"synthetic-read-only"}

@app.get("/api/employees")
def list_employees(department: Optional[str]=None):
    rows=DATA["employees"]
    if department:
        rows=[e for e in rows if e["department"].lower()==department.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/employees/{employee_id}")
def get_employee(employee_id: str):
    return _employee(employee_id)

@app.get("/api/leave-balances")
def leave_balances(employee_id: Optional[str]=None):
    rows=DATA["leave_balances"]
    if employee_id:
        _employee(employee_id)
        rows=[x for x in rows if x["employee_id"]==employee_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/workforce/summary")
def workforce_summary(department: Optional[str]=None):
    rows=DATA["employees"]
    if department:
        rows=[e for e in rows if e["department"].lower()==department.lower()]
    departments={}
    for e in rows:
        departments[e["department"]]=departments.get(e["department"],0)+1
    return {"employee_count":len(rows),"active_count":sum(e["employment_status"]=="active" for e in rows),
            "department_counts":departments,"locations":sorted({e["location"] for e in rows})}

@app.get("/api/skills")
def search_skills(skill: str=Query(min_length=2),department: Optional[str]=None):
    rows=[]
    for e in DATA["employees"]:
        if department and e["department"].lower()!=department.lower():
            continue
        matches=[s for s in e["skills"] if skill.lower() in s.lower()]
        if matches:
            rows.append({"employee_id":e["employee_id"],"department":e["department"],"role":e["role"],"matched_skills":matches})
    return {"query":skill,"count":len(rows),"items":rows}

@app.get("/api/training")
def list_training(employee_id: Optional[str]=None):
    if employee_id:
        _employee(employee_id)
    rows=DATA["training"]
    if employee_id:
        rows=[t for t in rows if t["employee_id"]==employee_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/policies")
def search_policies(q: Optional[str]=None):
    rows=DATA["policies"]
    if q:
        term=q.lower()
        rows=[p for p in rows if term in (p["title"]+" "+p["category"]+" "+p["summary"]+" "+" ".join(p["keywords"])).lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/policies/{policy_id}")
def get_policy(policy_id: str):
    row=next((p for p in DATA["policies"] if p["policy_id"]==policy_id),None)
    if row is None:
        raise HTTPException(status_code=404,detail="Policy not found")
    return row
