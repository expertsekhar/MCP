"""Transport-neutral MCP facade; register these functions with an MCP SDK."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)
def _get(path,params=None):
    r=_client.get(path,params=params); r.raise_for_status(); return r.json()
def list_documents(category=None,classification=None):
    return _get("/api/documents",{"category":category,"classification":classification})
def get_document(document_id:str):
    return _get(f"/api/documents/{document_id}")
def search_knowledge(query:str,category=None):
    return _get("/api/search",{"q":query,"category":category})
def list_policies():
    return _get("/api/policies")
def get_policy_context(policy_id:str):
    return _get(f"/api/policies/{policy_id}")
def list_knowledge_categories():
    return _get("/api/knowledge/categories")
def get_knowledge_summary():
    return _get("/api/knowledge/summary")
