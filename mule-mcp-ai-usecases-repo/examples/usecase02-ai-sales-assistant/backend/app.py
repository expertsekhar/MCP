from pathlib import Path
import json
from fastapi import FastAPI, HTTPException
DATA=json.loads((Path(__file__).resolve().parents[1]/"data/sales.json").read_text())
accounts=DATA["accounts"]; opportunities=DATA["opportunities"]; campaigns=DATA["campaigns"]
app=FastAPI(title="AI Sales Assistant API",version="1.0.0")
@app.get("/api/health")
def health(): return {"status":"ok","service":"sales-assistant"}
@app.get("/api/accounts")
def list_accounts(): return {"count":len(accounts),"items":accounts}
@app.get("/api/accounts/{account_id}")
def get_account(account_id:str):
 a=next((x for x in accounts if x["account_id"]==account_id),None)
 if not a: raise HTTPException(404,"Account not found")
 return {"account":a,"opportunities":[x for x in opportunities if x["account_id"]==account_id]}
@app.get("/api/opportunities")
def list_opportunities(stage:str|None=None,account_id:str|None=None):
 rows=opportunities
 if stage: rows=[x for x in rows if x["stage"]==stage]
 if account_id: rows=[x for x in rows if x["account_id"]==account_id]
 return {"count":len(rows),"items":rows}
@app.get("/api/opportunities/{opportunity_id}")
def get_opportunity(opportunity_id:str):
 x=next((x for x in opportunities if x["opportunity_id"]==opportunity_id),None)
 if not x: raise HTTPException(404,"Opportunity not found")
 return x
@app.get("/api/forecast")
def get_sales_forecast():
 gross=sum(x["amount"] for x in opportunities)
 weighted=sum(x["amount"]*x["probability"] for x in opportunities)
 return {"opportunity_count":len(opportunities),"gross_pipeline":gross,"weighted_pipeline":round(weighted,2),"currency":"INR","method":"amount multiplied by fixture probability"}
@app.get("/api/campaigns")
def get_marketing_campaigns(): return {"count":len(campaigns),"items":campaigns}
