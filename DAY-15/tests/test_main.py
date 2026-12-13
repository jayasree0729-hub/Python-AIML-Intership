from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200

def test_prediction():
    response = client.post("/predict", json={"attendance": 80, "internal_mark": 70})
    assert response.status_code == 200
    assert "predicted_marks" in response.json()

def test_history():
    response = client.get("/history")
    assert response.status_code == 200
