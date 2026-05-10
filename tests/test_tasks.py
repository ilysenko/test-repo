from fastapi.testclient import TestClient


def test_list_tasks_empty(client: TestClient) -> None:
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_create_task(client: TestClient) -> None:
    response = client.post("/tasks", json={"title": "buy milk"})
    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["title"] == "buy milk"
    assert body["description"] is None
    assert body["done"] is False
    assert "created_at" in body


def test_create_task_rejects_empty_title(client: TestClient) -> None:
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_get_task(client: TestClient) -> None:
    created = client.post("/tasks", json={"title": "read book"}).json()
    response = client.get(f"/tasks/{created['id']}")
    assert response.status_code == 200
    assert response.json() == created


def test_get_missing_task_returns_404(client: TestClient) -> None:
    response = client.get("/tasks/999")
    assert response.status_code == 404


def test_replace_task(client: TestClient) -> None:
    created = client.post("/tasks", json={"title": "draft"}).json()
    response = client.put(
        f"/tasks/{created['id']}",
        json={"title": "final", "description": "done", "done": True},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["title"] == "final"
    assert body["description"] == "done"
    assert body["done"] is True


def test_patch_task(client: TestClient) -> None:
    created = client.post("/tasks", json={"title": "task"}).json()
    response = client.patch(f"/tasks/{created['id']}", json={"done": True})
    assert response.status_code == 200
    body = response.json()
    assert body["done"] is True
    assert body["title"] == "task"


def test_patch_missing_task_returns_404(client: TestClient) -> None:
    response = client.patch("/tasks/42", json={"done": True})
    assert response.status_code == 404


def test_delete_task(client: TestClient) -> None:
    created = client.post("/tasks", json={"title": "trash"}).json()
    response = client.delete(f"/tasks/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404


def test_delete_missing_task_returns_404(client: TestClient) -> None:
    response = client.delete("/tasks/999")
    assert response.status_code == 404


def test_count_tasks(client: TestClient) -> None:
    assert client.get("/tasks/count").json() == {"count": 0}
    client.post("/tasks", json={"title": "a"})
    client.post("/tasks", json={"title": "b"})
    assert client.get("/tasks/count").json() == {"count": 2}
