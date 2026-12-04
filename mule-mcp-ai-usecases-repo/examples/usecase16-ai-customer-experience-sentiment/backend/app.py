"""Read-only synthetic customer experience API."""
import json
from collections import Counter
from pathlib import Path
from typing import Optional
from fastapi import FastAPI, HTTPException

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"feedback.json").read_text(encoding="utf-8"))
ROWS=DATA["feedback"]
app=FastAPI(title="AI Customer Experience API",version="1.0.0",
            description="Synthetic feedback, NPS, CSAT and sentiment summaries.")

@app.get("/api/health")
def health():
    return {"status":"ok","service":"customer-experience","mode":"synthetic-read-only"}

@app.get("/api/feedback")
def list_feedback(channel: Optional[str]=None,sentiment: Optional[str]=None):
    rows=ROWS
    if channel:
        rows=[x for x in rows if x["channel"].lower()==channel.lower()]
    if sentiment:
        rows=[x for x in rows if x["sentiment"].lower()==sentiment.lower()]
    return {"count":len(rows),"items":rows}

@app.get("/api/feedback/{feedback_id}")
def get_feedback(feedback_id: str):
    row=next((x for x in ROWS if x["feedback_id"]==feedback_id),None)
    if row is None:
        raise HTTPException(status_code=404,detail="Feedback not found")
    return row

@app.get("/api/sentiment/summary")
def sentiment_summary():
    counts=Counter(x["sentiment"] for x in ROWS)
    total=len(ROWS)
    return {"as_of":DATA["as_of"],"total_responses":total,
            "counts":{k:counts.get(k,0) for k in ("positive","neutral","negative")},
            "percentages":{k:round(counts.get(k,0)*100/total,1) for k in ("positive","neutral","negative")},
            "method":"curated fixture sentiment labels"}

@app.get("/api/metrics/nps")
def nps_summary():
    scores=[x["nps"] for x in ROWS if isinstance(x.get("nps"),int)]
    promoters=sum(s>=9 for s in scores)
    detractors=sum(s<=6 for s in scores)
    total=len(scores)
    return {"response_count":total,"promoters":promoters,"passives":total-promoters-detractors,
            "detractors":detractors,"nps":round((promoters-detractors)*100/total,1) if total else None,
            "definition":"percentage promoters (9-10) minus percentage detractors (0-6)"}

@app.get("/api/metrics/csat")
def csat_summary():
    scores=[x["csat"] for x in ROWS if isinstance(x.get("csat"),int)]
    satisfied=sum(s>=4 for s in scores)
    return {"response_count":len(scores),"satisfied_responses":satisfied,
            "csat_percent":round(satisfied*100/len(scores),1) if scores else None,
            "definition":"percentage of responses scoring 4 or 5 on a 5-point scale"}

@app.get("/api/themes")
def feedback_themes():
    counts=Counter(x["theme"] for x in ROWS)
    return {"total_responses":len(ROWS),"themes":[{"theme":k,"count":v} for k,v in sorted(counts.items(),key=lambda x:(-x[1],x[0]))]}

@app.get("/api/experience/exceptions")
def experience_exceptions():
    items=[]
    for row in ROWS:
        flags=[]
        if row["sentiment"]=="negative":
            flags.append("negative_feedback")
        if row["csat"]<=2:
            flags.append("low_csat")
        if row["nps"]<=6:
            flags.append("nps_detractor")
        if flags:
            items.append({"feedback_id":row["feedback_id"],"channel":row["channel"],
                          "theme":row["theme"],"flags":flags})
    return {"count":len(items),"items":items,"method":"transparent rules over synthetic survey fields"}
