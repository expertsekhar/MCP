"""Run with uvicorn backend.app:app running on localhost:8000."""
import json,urllib.request
base="http://127.0.0.1:8000"
paths=["/api/health","/api/customers","/api/customers/C1001/account","/api/invoices","/api/invoices?status=overdue","/api/invoices/INV-2026-1002","/api/customers/C1001/payments","/api/billing/summary","/api/billing/exceptions"]
for path in paths:
    with urllib.request.urlopen(base+path,timeout=5) as r:
        json.loads(r.read()); print(f"PASS {path} ({r.status})")
