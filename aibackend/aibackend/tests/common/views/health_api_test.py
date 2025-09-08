"""Test cases for Health API endpoint."""
import sys
import os

# Add the aibackend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '../../../..', 'aibackend'))

from fastapi.testclient import TestClient
from main import app


def test_health_api():
    """Test health API endpoint functionality."""
    client = TestClient(app)
    response = client.get("/api/v1/health")
    
    # Check status code
    assert response.status_code == 200
    
    # Check response data  
    data = response.json()
    assert data["success"] is True
    assert data["message"] == "Service is healthy."
    assert "timestamp" in data
    assert "data" in data
    assert "errors" in data
    

def test_health_api_snapshot(snapshot):
    """Test health API response using real snapshot testing."""
    client = TestClient(app)
    response = client.get("/api/v1/health")
    data = response.json()
    
    # Remove timestamp for consistent snapshot (it changes every time)
    snapshot_data = {k: v for k, v in data.items() if k != "timestamp"}
    
    # This will create/compare with actual snapshot file
    snapshot.assert_match(snapshot_data, "health_api_response.json")