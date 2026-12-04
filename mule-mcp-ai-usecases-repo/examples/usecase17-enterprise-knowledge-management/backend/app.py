"""Read-only synthetic enterprise knowledge API."""
import json,re
from pathlib import Path
from typing import Optional
from fastapi import FastAPI,HTTPException

DATA=json.loads((Path(__file__).resolve().parents[1]/"data"/"documents.json").read_text(encoding="utf-8"))
DOCS=DATA["documents"]
app=FastAPI(title="Enterprise Knowledge API",version="1.0.0",
 description="Synthetic document discovery and deterministic keyword retrieval.")

def tokens(value):
    return {t for t in re.findall(r"[a-z0-9]+",value.lower()) if len(t)>1}

@app.get("/api/health")
def health():
    return {"status":"ok","service":"enterprise-knowledge","mode":"synthetic-read-only"}

@app.get("/api/documents")
def list_documents(category:Optional[str]=None,classification:Optional[str]=None):
    rows=DOCS
    if category: rows=[d for d in rows if d["category"].lower()==category.lower()]
    if classification: rows=[d for d in rows if d["classification"].lower()==classification.lower()]
    return {"count":len(rows),"items":[{k:v for k,v in d.items() if k!="content"} for d in rows]}

@app.get("/api/documents/{document_id}")
def get_document(document_id:str):
    doc=next((d for d in DOCS if d["document_id"]==document_id),None)
    if not doc: raise HTTPException(status_code=404,detail="Document not found")
    return doc

@app.get("/api/search")
def search_knowledge(q:str,category:Optional[str]=None):
    query=tokens(q)
    if not query: raise HTTPException(status_code=400,detail="Query must contain searchable terms")
    matches=[]
    for doc in DOCS:
        if category and doc["category"].lower()!=category.lower(): continue
        title=tokens(doc["title"]); summary=tokens(doc["summary"]); content=tokens(doc["content"])
        score=4*len(query & title)+2*len(query & summary)+len(query & content)
        if score:
            matches.append({"document_id":doc["document_id"],"title":doc["title"],
             "category":doc["category"],"classification":doc["classification"],
             "version":doc["version"],"owner":doc["owner"],"updated_at":doc["updated_at"],
             "source_path":doc["source_path"],"score":score,
             "snippet":doc["summary"]})
    matches.sort(key=lambda x:(-x["score"],x["document_id"]))
    return {"query":q,"method":"deterministic token overlap; not semantic search",
            "count":len(matches),"items":matches}

@app.get("/api/policies")
def list_policies():
    rows=[d for d in DOCS if d["category"] in ("security","hr","compliance","ai-governance")]
    return {"count":len(rows),"items":[{k:v for k,v in d.items() if k!="content"} for d in rows]}

@app.get("/api/policies/{policy_id}")
def get_policy_context(policy_id:str):
    doc=next((d for d in DOCS if d["document_id"]==policy_id and d["category"] in
              ("security","hr","compliance","ai-governance")),None)
    if not doc: raise HTTPException(status_code=404,detail="Policy not found")
    return doc

@app.get("/api/knowledge/categories")
def categories():
    return {"categories":sorted({d["category"] for d in DOCS})}

@app.get("/api/knowledge/summary")
def summary():
    from collections import Counter
    return {"as_of":DATA["as_of"],"document_count":len(DOCS),
      "by_category":dict(Counter(d["category"] for d in DOCS)),
      "by_classification":dict(Counter(d["classification"] for d in DOCS)),
      "retrieval":"keyword baseline only"}
