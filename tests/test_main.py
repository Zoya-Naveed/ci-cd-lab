# tests/test_main.py
import pytest
from app.main import app

@pytest.fixture
def client():
    return app.test_client()

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"CI/CD Lab App is running!" in response.data
