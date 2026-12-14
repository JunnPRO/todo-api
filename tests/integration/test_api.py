import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client():
    return TestClient(create_app())


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_todo_lifecycle(client):
    created = client.post("/todos", json={"title": "Demo"})
    assert created.status_code == 201
    todo_id = created.json()["id"]
    assert client.patch(f"/todos/{todo_id}/done").json()["done"] is True
    assert len(client.get("/todos").json()) == 1
    assert client.delete(f"/todos/{todo_id}").status_code == 204
    assert client.get("/todos").json() == []


@pytest.mark.parametrize("title", ["", "   ", "x" * 101])
def test_invalid_title(client, title):
    assert client.post("/todos", json={"title": title}).status_code == 422


def test_missing_todo(client):
    assert client.patch("/todos/99/done").status_code == 404
    assert client.delete("/todos/99").status_code == 404
