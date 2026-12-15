from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_asset_and_duplicate_conflict():
    payload = {
        "code": "TRB-TEST-001",
        "name": "Turbine Test 1",
        "category": "Turbine",
        "location": "Hall 1",
        "criticality": "high",
        "status": "active",
    }

    first = client.post("/assets", json=payload)
    assert first.status_code == 201

    duplicate = client.post("/assets", json=payload)
    assert duplicate.status_code == 409