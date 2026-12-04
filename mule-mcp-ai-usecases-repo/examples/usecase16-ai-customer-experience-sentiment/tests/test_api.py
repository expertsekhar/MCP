from fastapi.testclient import TestClient
from backend.app import app
client=TestClient(app)

def test_health_and_feedback():
    assert client.get("/api/health").json()["status"]=="ok"
    assert client.get("/api/feedback").json()["count"]==8
    assert client.get("/api/feedback/FB-1001").json()["sentiment"]=="positive"
    assert client.get("/api/feedback/UNKNOWN").status_code==404

def test_feedback_filters():
    assert client.get("/api/feedback",params={"sentiment":"negative"}).json()["count"]==3
    assert client.get("/api/feedback",params={"channel":"web_survey"}).json()["count"]==3

def test_sentiment_and_nps():
    sentiment=client.get("/api/sentiment/summary").json()
    assert sentiment["counts"]=={"positive":3,"neutral":2,"negative":3}
    nps=client.get("/api/metrics/nps").json()
    assert nps["response_count"]==8
    assert nps["nps"]==0.0

def test_csat_and_themes():
    csat=client.get("/api/metrics/csat").json()
    assert csat["satisfied_responses"]==4
    assert csat["csat_percent"]==50.0
    themes=client.get("/api/themes").json()
    assert themes["themes"][0]=={"theme":"support_resolution","count":3}

def test_experience_exceptions():
    result=client.get("/api/experience/exceptions").json()
    assert result["count"]==3
    assert any(x["feedback_id"]=="FB-1005" for x in result["items"])
