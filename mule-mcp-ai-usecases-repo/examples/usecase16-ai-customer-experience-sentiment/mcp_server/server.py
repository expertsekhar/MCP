"""Transport-neutral MCP facade; bind functions to MCP SDK handlers."""
from fastapi.testclient import TestClient
from backend.app import app
_client=TestClient(app)

def _get(path,params=None):
    response=_client.get(path,params=params)
    response.raise_for_status()
    return response.json()

def list_feedback(channel=None,sentiment=None):
    return _get("/api/feedback",{"channel":channel,"sentiment":sentiment})

def get_feedback(feedback_id: str):
    return _get(f"/api/feedback/{feedback_id}")

def get_sentiment_summary():
    return _get("/api/sentiment/summary")

def get_nps_summary():
    return _get("/api/metrics/nps")

def get_csat_summary():
    return _get("/api/metrics/csat")

def get_feedback_themes():
    return _get("/api/themes")

def get_experience_exceptions():
    return _get("/api/experience/exceptions")
