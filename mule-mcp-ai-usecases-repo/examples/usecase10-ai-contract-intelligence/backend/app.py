"""Read-only contract intelligence demo API using synthetic fixture data."""
import json
from datetime import date, timedelta
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException, Query

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "contracts.json"
DATA = json.loads(DATA_PATH.read_text(encoding="utf-8"))
app = FastAPI(title="AI Contract Intelligence API", version="1.0.0",
              description="Synthetic, read-only contract intelligence demonstration.")

def contracts():
    return DATA["contracts"]

def find_contract(contract_id: str):
    item = next((c for c in contracts() if c["contract_id"] == contract_id), None)
    if item is None:
        raise HTTPException(status_code=404, detail="Contract not found")
    return item

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "contract-intelligence", "mode": "synthetic-read-only"}

@app.get("/api/contracts")
def list_contracts(status: Optional[str] = None, contract_type: Optional[str] = None):
    rows = contracts()
    if status:
        rows = [c for c in rows if c["status"] == status]
    if contract_type:
        rows = [c for c in rows if c["contract_type"].lower() == contract_type.lower()]
    return {"count": len(rows), "items": rows}

@app.get("/api/contracts/{contract_id}")
def get_contract(contract_id: str):
    return find_contract(contract_id)

@app.get("/api/contracts/{contract_id}/clauses")
def contract_clauses(contract_id: str):
    item = find_contract(contract_id)
    return {"contract_id": contract_id, "count": len(item["clauses"]), "items": item["clauses"]}

@app.get("/api/clauses/search")
def search_clauses(q: str = Query(min_length=2), contract_id: Optional[str] = None):
    rows = []
    for c in contracts():
        if contract_id and c["contract_id"] != contract_id:
            continue
        for clause in c["clauses"]:
            haystack = " ".join([clause["heading"], clause["type"], clause["text"]]).lower()
            if q.lower() in haystack:
                rows.append({"contract_id": c["contract_id"], "contract_title": c["title"], **clause})
    return {"query": q, "count": len(rows), "items": rows}

@app.get("/api/obligations")
def list_obligations(status: Optional[str] = None, owner: Optional[str] = None):
    rows = DATA["obligations"]
    if status:
        rows = [o for o in rows if o["status"] == status]
    if owner:
        rows = [o for o in rows if o["owner"].lower() == owner.lower()]
    return {"count": len(rows), "items": rows}

@app.get("/api/renewals")
def renewal_calendar(days_ahead: int = Query(default=180, ge=1, le=730)):
    today = date.today()
    end = today + timedelta(days=days_ahead)
    rows = []
    for c in contracts():
        expiry = date.fromisoformat(c["expiry_date"])
        if today <= expiry <= end:
            rows.append({**c, "days_to_expiry": (expiry - today).days})
    return {"as_of": today.isoformat(), "days_ahead": days_ahead, "count": len(rows),
            "items": sorted(rows, key=lambda x: x["expiry_date"])}

@app.get("/api/contracts/risks/summary")
def risk_summary():
    overdue = [o for o in DATA["obligations"] if o["status"] == "overdue"]
    high_clauses = [
        {"contract_id": c["contract_id"], "clause_id": cl["clause_id"],
         "heading": cl["heading"], "risk": cl["risk"]}
        for c in contracts() for cl in c["clauses"] if cl["risk"] == "high"
    ]
    today = date.today()
    renewals = [c["contract_id"] for c in contracts()
                if 0 <= (date.fromisoformat(c["expiry_date"]) - today).days <= 90]
    return {"contract_count": len(contracts()), "high_risk_clause_count": len(high_clauses),
            "high_risk_clauses": high_clauses, "overdue_obligation_count": len(overdue),
            "overdue_obligations": overdue, "renewals_within_90_days": renewals,
            "disclaimer": "Deterministic demo indicators only; not legal advice or a legal risk opinion."}
