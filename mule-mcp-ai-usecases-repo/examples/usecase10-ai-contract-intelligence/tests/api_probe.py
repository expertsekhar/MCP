"""Small smoke probe. Start uvicorn backend.app:app before running."""
import json
from urllib.request import urlopen
BASE = "http://127.0.0.1:8000"
for path in ["/api/health", "/api/contracts", "/api/contracts/CTR-1001",
             "/api/contracts/CTR-1001/clauses", "/api/clauses/search?q=renewal",
             "/api/obligations", "/api/renewals", "/api/contracts/risks/summary"]:
    with urlopen(BASE + path, timeout=5) as response:
        payload = json.loads(response.read().decode("utf-8"))
        print(response.status, path, payload.get("count", payload.get("status", "ok")))
