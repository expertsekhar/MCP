"""Smoke probe; start uvicorn backend.app:app first."""
import json
from urllib.request import urlopen
BASE="http://127.0.0.1:8000"
for path in ["/api/health","/api/risks","/api/controls","/api/evidence",
             "/api/audit/findings","/api/compliance/summary","/api/remediation/overdue"]:
    with urlopen(BASE+path,timeout=5) as r:
        data=json.loads(r.read().decode())
        print(r.status,path,data.get("count",data.get("status","ok")))
