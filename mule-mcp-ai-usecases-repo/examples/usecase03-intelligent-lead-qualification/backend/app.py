from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
ROOT=Path(__file__).resolve().parents[1]
leads=json.loads((ROOT/"data/leads.json").read_text())
engagement=json.loads((ROOT/"data/engagement.json").read_text())
app=FastAPI(title="Intelligent Lead Qualification API",version="1.0.0")
def score(lead):
 total=sum(lead[k] for k in ("fit_score","intent_score","engagement_score","profile_completeness_score"))
 band="HOT" if total>=75 else "WARM" if total>=50 else "COLD"
 return {"lead_id":lead["lead_id"],"score":total,"band":band,"components":{"fit":lead["fit_score"],"intent":lead["intent_score"],"engagement":lead["engagement_score"],"profile_completeness":lead["profile_completeness_score"]},"consent_status":lead["consent_status"],"scoring_note":"Deterministic illustrative rules; not predictive"}
@app.get("/api/health")
def health(): return {"status":"ok","service":"lead-qualification"}
@app.get("/api/leads")
def list_leads(band:str|None=None):
 rows=[{"lead":x,"qualification":score(x)} for x in leads]
 if band: rows=[x for x in rows if x["qualification"]["band"]==band.upper()]
 return {"count":len(rows),"items":rows}
@app.get("/api/leads/{lead_id}")
def get_lead(lead_id:str):
 x=next((x for x in leads if x["lead_id"]==lead_id),None)
 if not x: raise HTTPException(404,"Lead not found")
 return {"lead":x,"qualification":score(x)}
@app.get("/api/leads/{lead_id}/qualification")
def qualify_lead(lead_id:str):
 x=next((x for x in leads if x["lead_id"]==lead_id),None)
 if not x: raise HTTPException(404,"Lead not found")
 return score(x)
@app.get("/api/campaign-engagement/{lead_id}")
def get_campaign_engagement(lead_id:str):
 x=next((x for x in engagement if x["lead_id"]==lead_id),None)
 if not x: raise HTTPException(404,"Engagement not found")
 return x
@app.get("/api/enrichment/search")
def search_enrichment(q:str):
 term=q.lower().strip()
 if not term: return {"count":0,"items":[]}
 rows=[x for x in leads if term in " ".join(str(x.get(k,"")) for k in ("name","company","industry","role")).lower()]
 return {"count":len(rows),"items":[{"lead_id":x["lead_id"],"company":x["company"],"industry":x["industry"],"role":x["role"]} for x in rows]}
