from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_funnel():
    response = client.get("/funnel")
    assert response.status_code == 200