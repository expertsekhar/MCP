"""Run after starting uvicorn backend.app:app."""
import json
from urllib.request import urlopen
for path in ["/api/health","/api/campaigns","/api/leads","/api/segments","/api/opportunities","/api/sales/performance","/api/marketing/roi","/api/marketing/exceptions"]:
    with urlopen("http://127.0.0.1:8000"+path,timeout=5) as r:
        d=json.loads(r.read().decode()); print(r.status,path,d.get("count",d.get("status","ok")))
