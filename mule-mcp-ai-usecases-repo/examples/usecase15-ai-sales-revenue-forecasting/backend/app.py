"""Read-only synthetic sales pipeline and forecasting API."""
import json
from datetime import date
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"sales.json").read_text(encoding="utf-8"))
OPPS=DATA["opportunities"]
app=FastAPI(title="AI Sales & Revenue Forecast API",version="1.0.0",
            description="Synthetic pipeline and deterministic illustrative forecast.")

def _get(opportunity_id: str):
    row=next((x for x in OPPS if x["opportunity_id"]==opportunity_id),None)
    if row is None:
        raise HTTPException(status_code=404,detail="Opportunity not found")
    return row

def _active():
    return [x for x in OPPS if x["stage"]!="Closed Won"]

@app.get("/api/health")
def health():
    return {"status":"ok","service":"sales-forecast","mode":"synthetic-read-only"}

@app.get("/api/opportunities")
def list_opportunities(stage: Optional[str]=None,owner: Optional[str]=None):
    rows=OPPS
    if stage:
        rows=[x for x in rows if x["stage"].lower()==stage.lower()]
    if owner:
        rows=[x for x in rows if x["owner"].lower()==owner.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/opportunities/{opportunity_id}")
def get_opportunity(opportunity_id: str):
    return _get(opportunity_id)

@app.get("/api/forecast")
def revenue_forecast():
    active=_active()
    gross=sum(x["amount"] for x in active)
    weighted=round(sum(x["amount"]*x["probability"]/100 for x in active),2)
    closed=sum(x["amount"] for x in OPPS if x["stage"]=="Closed Won")
    return {"as_of":DATA["as_of"],"currency":DATA["currency"],"active_opportunities":len(active),
            "gross_pipeline":gross,"weighted_pipeline":weighted,"closed_won_value":closed,
            "method":"sum(amount * probability / 100)","classification":"illustrative_pipeline_forecast"}

@app.get("/api/forecast/stages")
def stage_forecast():
    result={}
    for x in OPPS:
        bucket=result.setdefault(x["stage"],{"count":0,"gross_amount":0,"weighted_amount":0})
        bucket["count"]+=1
        bucket["gross_amount"]+=x["amount"]
        bucket["weighted_amount"]+=round(x["amount"]*x["probability"]/100,2)
    return {"currency":DATA["currency"],"stages":result}

@app.get("/api/deal-risks")
def deal_risks():
    today=date.fromisoformat(DATA["as_of"])
    risks=[]
    for x in _active():
        flags=[]
        if date.fromisoformat(x["expected_close"])<today:
            flags.append("expected_close_date_passed")
        if (today-date.fromisoformat(x["last_activity"])).days>21:
            flags.append("no_recent_activity_21d")
        if x["probability"]<30:
            flags.append("low_probability")
        if flags:
            risks.append({"opportunity_id":x["opportunity_id"],"account":x["account"],"name":x["name"],
                          "amount":x["amount"],"owner":x["owner"],"risk_flags":flags})
    return {"count":len(risks),"items":risks,"rule_basis":"deterministic fixture thresholds"}

@app.get("/api/sales/performance")
def sales_performance():
    result={}
    for x in OPPS:
        bucket=result.setdefault(x["owner"],{"opportunity_count":0,"gross_pipeline":0,"weighted_pipeline":0,"closed_won_value":0})
        bucket["opportunity_count"]+=1
        if x["stage"]=="Closed Won":
            bucket["closed_won_value"]+=x["amount"]
        else:
            bucket["gross_pipeline"]+=x["amount"]
            bucket["weighted_pipeline"]+=round(x["amount"]*x["probability"]/100,2)
    return {"currency":DATA["currency"],"as_of":DATA["as_of"],"owners":result}
