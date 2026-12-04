"""Smoke probe; start uvicorn backend.app:app first."""
import json
from urllib.request import urlopen
BASE = "http://127.0.0.1:8000"
for path in ["/api/health", "/api/production/lines", "/api/work-orders",
             "/api/downtime", "/api/quality/defects", "/api/oee",
             "/api/manufacturing/exceptions"]:
    with urlopen(BASE + path, timeout=5) as response:
        data = json.loads(response.read().decode("utf-8"))
        print(response.status, path, data.get("count", data.get("status")))
