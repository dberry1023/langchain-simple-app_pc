import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app import app

@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_check(client):
    """Test the health endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_ask_no_question(client):
    """Test asking without a question"""
    response = client.post('/ask', json={})
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data
    assert data['error'] == 'No question provided'

def test_ask_with_question(client):
    """Test asking with a valid question"""
    response = client.post('/ask', json={'question': 'What is Python?'})
    data = response.get_json()

    # Should either succeed with answer or fail with error
    if response.status_code == 200:
        assert 'question' in data
        assert 'answer' in data
        assert data['question'] == 'What is Python?'
    else:
        # If API key is missing or invalid
        assert 'error' in data

def test_ask_endpoint_json_format(client):
    """Test that ask endpoint requires JSON"""
    response = client.post('/ask', data='not json')
    assert response.status_code in [400, 415]  # Bad request or unsupported media type

def test_ask_empty_question(client):
    """Test asking with empty question string"""
    response = client.post('/ask', json={'question': ''})
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data
