from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_document_listing():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/documents").json()["count"]==6
    assert client.get("/api/documents",params={"category":"security"}).json()["count"]==1

def test_document_detail_and_not_found():
    assert client.get("/api/documents/DOC-1001").json()["title"]=="Information Security Policy"
    assert client.get("/api/documents/UNKNOWN").status_code==404

def test_keyword_search_and_category_filter():
    result=client.get("/api/search",params={"q":"multifactor access control"}).json()
    assert result["count"]>=1
    assert result["items"][0]["document_id"]=="DOC-1001"
    assert client.get("/api/search",params={"q":"retention","category":"compliance"}).json()["items"][0]["document_id"]=="DOC-1003"

def test_invalid_search_and_policies():
    assert client.get("/api/search",params={"q":"!!!"}).status_code==400
    assert client.get("/api/policies").json()["count"]==4
    assert client.get("/api/policies/DOC-1003").json()["category"]=="compliance"
    assert client.get("/api/policies/UNKNOWN").status_code==404

def test_categories_and_summary():
    assert "security" in client.get("/api/knowledge/categories").json()["categories"]
    summary=client.get("/api/knowledge/summary").json()
    assert summary["document_count"]==6
    assert summary["by_classification"]["internal"]==5
