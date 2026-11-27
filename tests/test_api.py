from fastapi.testclient import TestClient
from app.main import app

def test_health():
    with TestClient(app) as c:
        assert c.get("/health").json()["status"]=="ok"

def test_analyze():
    with TestClient(app) as c:
        r=c.post("/api/analyze",json={"sender":"it@example.test","subject":"Urgent verify","body":"Verify your password immediately at http://login-example.test"})
        assert r.status_code==200
        assert r.json()["risk_score"]>=0
