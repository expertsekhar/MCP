from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)
def test_health(): assert client.get('/api/health').json()['status']=='ok'
def test_summary():
 d=client.get('/api/finance/summary').json()
 assert d['invoice_count']==4 and d['total_invoiced']==640000 and d['total_outstanding']==370000
 assert d['overdue_outstanding']==100000 and d['payments_received']==175000 and d['unapplied_receipts']==15000
def test_invoice_lookup():
 assert client.get('/api/invoices/INV-9001').status_code==200
 assert client.get('/api/invoices/NOPE').status_code==404
def test_filter(): assert [x['invoice_id'] for x in client.get('/api/invoices?status=overdue').json()]==['INV-9001']
def test_ageing():
 d=client.get('/api/finance/receivables-ageing').json()
 assert d['total_outstanding']==370000 and d['buckets']['over_60_days']==90000
def test_exceptions():
 d=client.get('/api/finance/exceptions').json()
 assert len(d['overdue_invoices'])==1 and len(d['disputed_invoices'])==1 and len(d['unapplied_receipts'])==1
