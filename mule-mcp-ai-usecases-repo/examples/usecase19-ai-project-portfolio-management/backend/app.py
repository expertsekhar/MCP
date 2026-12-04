"""Read-only synthetic project and portfolio API."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI,HTTPException

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"portfolio.json").read_text(encoding="utf-8"))
app=FastAPI(title="Enterprise Project Portfolio API",version="1.0.0",
 description="Synthetic project, milestone, resource, dependency and risk data.")

def filter_rows(rows,key,value):
    return [x for x in rows if not value or x[key].lower()==value.lower()]

@app.get("/api/health")
def health():
    return {"status":"ok","service":"project-portfolio","mode":"synthetic-read-only"}

@app.get("/api/projects")
def list_projects(status:Optional[str]=None,health:Optional[str]=None):
    rows=filter_rows(DATA["projects"],"status",status)
    rows=filter_rows(rows,"health",health)
    return {"count":len(rows),"items":rows}

@app.get("/api/projects/{project_id}")
def get_project(project_id:str):
    item=next((x for x in DATA["projects"] if x["project_id"]==project_id),None)
    if item is None: raise HTTPException(status_code=404,detail="Project not found")
    return item

@app.get("/api/milestones")
def list_milestones(project_id:Optional[str]=None):
    rows=[x for x in DATA["milestones"] if not project_id or x["project_id"]==project_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/resources")
def list_resources(project_id:Optional[str]=None):
    rows=[x for x in DATA["resources"] if not project_id or x["project_id"]==project_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/dependencies")
def list_dependencies(project_id:Optional[str]=None):
    rows=[x for x in DATA["dependencies"] if not project_id or x["project_id"]==project_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/risks")
def list_risks(project_id:Optional[str]=None):
    rows=[x for x in DATA["risks"] if not project_id or x["project_id"]==project_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/portfolio/summary")
def portfolio_summary():
    projects=DATA["projects"]
    budget=sum(x["budget_inr"] for x in projects)
    actual=sum(x["actual_cost_inr"] for x in projects)
    return {
      "as_of":DATA["as_of"],"project_count":len(projects),
      "by_health":{h:sum(x["health"]==h for x in projects) for h in ("green","amber","red")},
      "total_budget_inr":budget,"actual_cost_inr":actual,
      "budget_remaining_inr":budget-actual,
      "budget_variance_inr":actual-budget,
      "overdue_milestones":sum(x["status"]=="overdue" for x in DATA["milestones"]),
      "open_or_monitoring_risks":sum(x["status"]!="closed" for x in DATA["risks"]),
      "blocked_dependencies":sum(x["status"]=="blocked" for x in DATA["dependencies"])
    }

@app.get("/api/portfolio/exceptions")
def portfolio_exceptions():
    items=[]
    for p in DATA["projects"]:
        flags=[]
        if p["health"]=="red": flags.append("red_health")
        if p["schedule_status"] in ("at_risk","delayed"): flags.append("schedule_attention")
        if p["actual_cost_inr"]>p["budget_inr"]: flags.append("budget_overrun")
        if flags: items.append({"project_id":p["project_id"],"name":p["name"],"flags":flags})
    for m in DATA["milestones"]:
        if m["status"]=="overdue":
            items.append({"project_id":m["project_id"],"milestone_id":m["milestone_id"],"flags":["overdue_milestone"]})
    for d in DATA["dependencies"]:
        if d["status"] in ("blocked","at_risk"):
            items.append({"project_id":d["project_id"],"dependency_id":d["dependency_id"],"flags":["dependency_"+d["status"]]})
    return {"count":len(items),"items":items,"method":"transparent rules over synthetic fixture fields"}
