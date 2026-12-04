from fastapi import FastAPI, HTTPException
from pathlib import Path
import json

app = FastAPI(title="Customer 360 Mock System API", version="1.0.0")
DATA = json.loads((Path(__file__).resolve().parents[1] / "data/customer360.json").read_text())
CUSTOMERS = DATA["customers"]

@app.get("/api/health")
def health():
    return {"status": "ok", "service": "customer360"}

@app.get("/api/customers")
def list_customers():
    return [{"id": c["id"], "name": c["name"], "segment": c["segment"], "status": c["status"],
             "health_score": c["crm"]["health_score"]} for c in CUSTOMERS]

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):
    customer = next((c for c in CUSTOMERS if c["id"] == customer_id), None)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer

@app.get("/api/customers/{customer_id}/insights")
def customer_insights(customer_id: str):
    customer = next((c for c in CUSTOMERS if c["id"] == customer_id), None)
    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    opportunity_value = sum(o["amount"] for o in customer["crm"]["open_opportunities"])
    tickets = customer["support"]["tickets"]
    flags = []
    if customer["crm"]["health_score"] < 50:
        flags.append("low_health_score")
    if customer["billing"]["overdue"] > 0:
        flags.append("overdue_balance")
    if any(t["priority"] == "High" and t["status"] in ("Open", "Pending") for t in tickets):
        flags.append("high_priority_ticket")
    return {
        "customer_id": customer["id"], "name": customer["name"],
        "health_score": customer["crm"]["health_score"],
        "open_opportunities_value": opportunity_value,
        "open_tickets": customer["support"]["open_tickets"],
        "outstanding": customer["billing"]["outstanding"],
        "overdue": customer["billing"]["overdue"],
        "status": customer["status"], "risk_flags": flags
    }
