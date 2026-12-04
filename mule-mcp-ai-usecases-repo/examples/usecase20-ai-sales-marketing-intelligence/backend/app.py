"""Read-only synthetic sales and marketing intelligence API."""
import json
from pathlib import Path
from typing import Optional
from fastapi import FastAPI,HTTPException
DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"sales_marketing.json").read_text(encoding="utf-8"))
app=FastAPI(title="Sales & Marketing Intelligence API",version="1.0.0")

def lookup(rows,key,value):
    item=next((x for x in rows if x[key]==value),None)
    if item is None: raise HTTPException(status_code=404,detail="Record not found")
    return item

@app.get("/api/health")
def health(): return {"status":"ok","mode":"synthetic-read-only","as_of":DATA["as_of"]}

@app.get("/api/campaigns")
def campaigns(channel:Optional[str]=None):
    rows=[x for x in DATA["campaigns"] if not channel or x["channel"].lower()==channel.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/campaigns/{campaign_id}")
def campaign(campaign_id:str): return lookup(DATA["campaigns"],"campaign_id",campaign_id)

@app.get("/api/leads")
def leads(status:Optional[str]=None,campaign_id:Optional[str]=None):
    rows=[x for x in DATA["leads"] if (not status or x["status"]==status) and (not campaign_id or x["source_campaign"]==campaign_id)]
    return {"count":len(rows),"items":rows}

@app.get("/api/leads/{lead_id}")
def lead(lead_id:str): return lookup(DATA["leads"],"lead_id",lead_id)

@app.get("/api/segments")
def segments(): return {"count":len(DATA["segments"]),"items":DATA["segments"]}

@app.get("/api/opportunities")
def opportunities(campaign_id:Optional[str]=None):
    rows=[x for x in DATA["opportunities"] if not campaign_id or x["campaign_id"]==campaign_id]
    return {"count":len(rows),"items":rows}

@app.get("/api/sales/performance")
def sales_performance():
    rows=[]
    for x in DATA["sales_targets"]:
        attainment=x["closed_won_inr"]/x["target_inr"]*100 if x["target_inr"] else 0
        rows.append({**x,"attainment_percent":round(attainment,2)})
    gross=sum(x["amount_inr"] for x in DATA["opportunities"])
    weighted=sum(x["amount_inr"]*x["probability"] for x in DATA["opportunities"])
    return {"reps":rows,"gross_pipeline_inr":gross,"weighted_pipeline_inr":round(weighted,2)}

@app.get("/api/marketing/roi")
def marketing_roi():
    rows=[]
    for c in DATA["campaigns"]:
        roi=(c["attributed_revenue_inr"]-c["spend_inr"])/c["spend_inr"]*100 if c["spend_inr"] else None
        rows.append({**c,"roi_percent":round(roi,2) if roi is not None else None,
                     "cost_per_lead_inr":round(c["spend_inr"]/c["leads_generated"],2) if c["leads_generated"] else None})
    spend=sum(x["spend_inr"] for x in DATA["campaigns"])
    revenue=sum(x["attributed_revenue_inr"] for x in DATA["campaigns"])
    return {"campaigns":rows,"total_spend_inr":spend,"illustrative_attributed_revenue_inr":revenue,
            "portfolio_roi_percent":round((revenue-spend)/spend*100,2) if spend else None}

@app.get("/api/marketing/exceptions")
def marketing_exceptions():
    items=[]
    for c in DATA["campaigns"]:
        if c["leads_generated"]==0: items.append({"campaign_id":c["campaign_id"],"flag":"zero_leads"})
        if c["spend_inr"]>c["attributed_revenue_inr"]: items.append({"campaign_id":c["campaign_id"],"flag":"negative_illustrative_roi"})
    for l in DATA["leads"]:
        if l["status"]=="disqualified": items.append({"lead_id":l["lead_id"],"flag":"disqualified_lead"})
    return {"count":len(items),"items":items,"method":"transparent fixture-based rules"}
