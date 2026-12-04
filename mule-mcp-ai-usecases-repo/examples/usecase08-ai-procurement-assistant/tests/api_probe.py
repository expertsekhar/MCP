"""Run with uvicorn backend.app:app running on localhost:8000."""
import json,urllib.request
base="http://127.0.0.1:8000"
paths=["/api/health","/api/suppliers","/api/suppliers/SUP-001","/api/requisitions","/api/requisitions?status=pending_approval","/api/purchase-orders","/api/purchase-orders?status=at_risk","/api/purchase-orders/PO-8103","/api/procurement/summary","/api/procurement/exceptions"]
for path in paths:
    with urllib.request.urlopen(base+path,timeout=5) as r:
        json.loads(r.read()); print(f"PASS {path} ({r.status})")
