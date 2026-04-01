from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_create_and_list_users():
    r = client.post("/api/v1/users", json={"id": 1, "name": "Test User", "email": "test@example.com"})
    assert r.status_code == 201
    assert r.json()["name"] == "Test User"

    r = client.get("/api/v1/users")
    assert r.status_code == 200
    assert len(r.json()) >= 1


def test_get_user_not_found():
    r = client.get("/api/v1/users/99999")
    assert r.status_code == 404
