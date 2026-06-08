import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_hello_world(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.data == b'Hello World'

def test_health_check(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b'OK'

def test_nonexistent_route(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404

def test_post_method_not_allowed(client):
    response = client.post('/')
    assert response.status_code == 405