# pyrefly: ignore [missing-import]
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to MediBridge AI"}

def test_register_user():
    response = client.post(
        "/api/v1/auth/register",
        json={"email": "testuser@example.com", "password": "password123", "role": "patient"}
    )
    # 200 if created, 400 if already exists (depends on DB state, this is just a smoke test)
    assert response.status_code in [200, 400]
