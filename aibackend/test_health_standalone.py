"""Standalone Health API tests that work without database setup."""
import os
import sys

# Add the aibackend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "aibackend"))

# noqa: E402 - imports after path manipulation
from fastapi.testclient import TestClient  # noqa: E402
from main import app  # noqa: E402


def test_health_api():
    """Test health API endpoint functionality."""
    print("🧪 Testing Health API endpoint...")
    
    client = TestClient(app)
    response = client.get("/api/v1/health")

    # Check status code
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    # Check response data
    data = response.json()
    assert data["success"] is True, f"Expected success=True, got {data['success']}"
    assert data["message"] == "Service is healthy.", f"Expected 'Service is healthy.', got {data['message']}"
    assert "timestamp" in data, "Timestamp field missing"
    assert "data" in data, "Data field missing"
    assert "errors" in data, "Errors field missing"
    
    print("✅ Health API test passed!")
    print(f"📝 Response: {data}")
    return True


def test_health_api_snapshot():
    """Test health API response using manual snapshot comparison."""
    print("📸 Testing Health API snapshot...")
    
    client = TestClient(app)
    response = client.get("/api/v1/health")
    data = response.json()

    # Remove timestamp for consistent comparison (snapshot testing concept)
    snapshot_data = {k: v for k, v in data.items() if k != "timestamp"}

    # Expected snapshot structure
    expected_snapshot = {
        "success": True,
        "message": "Service is healthy.",
        "data": None,
        "errors": None,
    }

    # Manual snapshot assertion (equivalent to snapshot testing)
    assert snapshot_data == expected_snapshot, f"Snapshot mismatch! Expected: {expected_snapshot}, Got: {snapshot_data}"
    
    print("✅ Health API snapshot test passed!")
    print(f"📸 Snapshot data: {snapshot_data}")
    return True


def run_all_tests():
    """Run all health API tests."""
    print("=" * 60)
    print("🚀 HEALTH API TEST SUITE")
    print("=" * 60)
    
    try:
        # Test 1: Basic functionality
        test_health_api()
        print()
        
        # Test 2: Snapshot testing
        test_health_api_snapshot()
        print()
        
        print("=" * 60)
        print("🎉 ALL TESTS PASSED! Health API is working correctly.")
        print("=" * 60)
        return True
        
    except Exception as e:
        print(f"❌ TEST FAILED: {e}")
        print("=" * 60)
        return False


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
