from fastapi.testclient import TestClient

from app.main import create_app


def test_health_endpoint() -> None:
    with TestClient(create_app()) as client:
        response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["service"] == "Enterprise AI Platform"
    assert data["version"] == "0.1.0"


def test_unknown_endpoint() -> None:
    with TestClient(create_app()) as client:
        response = client.get("/api/v1/unknown")

    assert response.status_code == 404
