import json,urllib.request
base='http://127.0.0.1:8000'
paths=['/api/health','/api/customers','/api/invoices','/api/invoices?status=overdue','/api/invoices/INV-9001','/api/customers/C-1001/payments','/api/finance/receivables-ageing','/api/finance/summary','/api/finance/cashflow','/api/finance/exceptions']
for path in paths:
 with urllib.request.urlopen(base+path,timeout=5) as r:
  json.loads(r.read()); print('PASS '+path)
