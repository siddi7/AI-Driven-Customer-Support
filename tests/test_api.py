import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_process_conversation():
    sample_conversation = {"conversation": "Hi, my app is crashing. Help!"}
    response = client.post("/process", json=sample_conversation)
    assert response.status_code == 200
    data = response.json()
    assert "summary" in data
    assert "actions" in data
    assert "sentiment" in data
    assert "resolution_recommendation" in data
    assert "routed_to" in data
    assert "estimated_resolution_time_days" in data

def test_invalid_request():
    response = client.post("/process", json={})
    assert response.status_code == 422  # Validation error
