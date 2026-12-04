"""Smoke probe; start uvicorn backend.app:app first."""
import json
from urllib.parse import quote
from urllib.request import urlopen
BASE="http://127.0.0.1:8000"
for path in ["/api/health","/api/documents","/api/search?q="+quote("access control"),
             "/api/policies","/api/knowledge/categories","/api/knowledge/summary"]:
    with urlopen(BASE+path,timeout=5) as r:
        data=json.loads(r.read().decode())
        print(r.status,path,data.get("count",data.get("status","ok")))
