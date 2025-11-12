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
    """Test that the predict endpoint exists and works with real model"""
    response = client.post(
        "/api/v1/predict",
        json={"sequence": "MKTVRQERLKSIVRILERSKEPVSGAQLAEELSVSRQVIVQDIAYLRSLGYNIVATPRGYVLAGG"}
    )
    # Should get a 200 response with real prediction results
    assert response.status_code == 200
    data = response.json()
    assert "sequence" in data
    assert "embedding_shape" in data
    assert "mean_embedding" in data
    assert "model_used" in data
    assert "device" in data
    assert data["sequence"] == "MKTVRQERLKSIVRILERSKEPVSGAQLAEELSVSRQVIVQDIAYLRSLGYNIVATPRGYVLAGG"
    # Verify we get real embeddings (3D shape: [batch, seq_len, embedding_dim])
    assert isinstance(data["embedding_shape"], list)
    assert len(data["embedding_shape"]) == 3  # [batch, seq, embed_dim]


def test_list_models_endpoint(client):
    """Test the models endpoint"""
    response = client.get("/api/v1/models")
    assert response.status_code == 200
    assert "models" in response.json()
    assert len(response.json()["models"]) > 0