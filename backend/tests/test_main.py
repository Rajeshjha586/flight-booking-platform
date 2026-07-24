from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_read_all_books():
    response = client.get("/books")

    assert response.status_code == 200
    assert len(response.json()) == 6
