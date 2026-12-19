Automated tests for Cloud Native API.
"""

from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_root_endpoint():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "running"


def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "healthy"


def test_status_endpoint():

    response = client.get("/status")

    assert response.status_code == 200

    assert response.json()["status"] == "operational"


def test_metrics_endpoint():

    response = client.get("/metrics")

    assert response.status_code == 200

    assert response.json()["uptime_status"] == "running"

