"""
🔍 SNAPSHOT TESTING EXPLANATION
===============================

Snapshot testing is like taking a "photo" of your API response and comparing it later.

EXAMPLE: Health API Snapshot Testing
"""
import json
import sys
import os

# Add the aibackend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'aibackend'))

from fastapi.testclient import TestClient
from main import app


def create_snapshot():
    """Create initial snapshot - run this once to capture expected output."""
    client = TestClient(app)
    response = client.get("/api/v1/health")
    data = response.json()
    
    # Remove timestamp (it changes every time)
    snapshot_data = {k: v for k, v in data.items() if k != "timestamp"}
    
    # Save snapshot to file
    with open("health_api_snapshot.json", "w") as f:
        json.dump(snapshot_data, f, indent=2)
    
    print("✅ Snapshot created!")
    print(f"📸 Snapshot saved: {snapshot_data}")


def test_against_snapshot():
    """Test current API response against saved snapshot."""
    client = TestClient(app)
    response = client.get("/api/v1/health")
    current_data = response.json()
    
    # Remove timestamp for comparison
    current_snapshot = {k: v for k, v in current_data.items() if k != "timestamp"}
    
    # Load saved snapshot
    try:
        with open("health_api_snapshot.json", "r") as f:
            saved_snapshot = json.load(f)
    except FileNotFoundError:
        print("❌ No snapshot found! Run create_snapshot() first")
        return False
    
    # Compare
    if current_snapshot == saved_snapshot:
        print("✅ Snapshot test PASSED - API response unchanged!")
        return True
    else:
        print("❌ Snapshot test FAILED - API response changed!")
        print(f"📸 Expected: {saved_snapshot}")
        print(f"🔍 Current:  {current_snapshot}")
        return False


def demo_snapshot_testing():
    """Demonstrate snapshot testing workflow."""
    print("=" * 50)
    print("🔍 SNAPSHOT TESTING DEMO")
    print("=" * 50)
    
    print("\n1️⃣ Creating initial snapshot...")
    create_snapshot()
    
    print("\n2️⃣ Testing against snapshot...")
    test_against_snapshot()
    
    print("\n3️⃣ What happens if API changes?")
    print("   If you modify Health API response structure,")
    print("   snapshot test will FAIL and alert you!")
    
    print("\n📚 BENEFITS:")
    print("   ✅ Catches unintended changes")
    print("   ✅ Easy to maintain")
    print("   ✅ Visual diff of changes")
    print("   ✅ Protects against regressions")


if __name__ == "__main__":
    demo_snapshot_testing()
