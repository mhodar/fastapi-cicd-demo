from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to my new CI/CD project"
    }


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_add():
    response = client.get("/add?a=10&b=20")
    assert response.status_code == 200
    assert response.json() == {"result": 30}

def test_multiply():
    response = client.get("/multiply?a=5&b=4")
    assert response.status_code == 200
    assert response.json() == {"result": 20}
def test_square():
    response = client.get("/square?number=6")
    assert response.status_code == 200
    assert response.json() == {"result": 36}