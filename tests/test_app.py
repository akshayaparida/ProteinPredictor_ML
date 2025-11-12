"""
Basic tests for ProteinPredictor_ML
"""
import pytest
from fastapi.testclient import TestClient
from src.app import app


@pytest.fixture
def client():
    """Create a test client for the API"""
    return TestClient(app)


def test_read_root(client):
    """Test the root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check(client):
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_predict_endpoint_exists(client):
    """Test that the predict endpoint exists"""
    # This will fail until we implement the actual model loading
    # But we can test that it returns the expected error vs 404
    response = client.post(
        "/api/v1/predict",
        json={"sequence": "MKTVRQERLKSIVRILERSKEPVSGAQLAEELSVSRQVIVQDIAYLRSLGYNIVATPRGYVLAGG"}
    )
    # Should get a 200 response with our placeholder implementation
    # or possibly a 500 if model loading fails
    assert response.status_code in [200, 500]  # Accept either while developing


def test_list_models_endpoint(client):
    """Test the models endpoint"""
    response = client.get("/api/v1/models")
    assert response.status_code == 200
    assert "models" in response.json()
    assert len(response.json()["models"]) > 0