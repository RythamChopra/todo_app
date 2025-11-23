import sys, os

# Add project root to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app import app

client = app.test_client()


def test_create_task():
    res = client.post("/api/tasks", json={"title": "Test Task"})
    assert res.status_code == 201
    data = res.get_json()
    assert data["title"] == "Test Task"
    assert "id" in data


def test_get_tasks():
    res = client.get("/api/tasks")
    assert res.status_code == 200
    assert isinstance(res.get_json(), list)


def test_get_single_task_not_found():
    res = client.get("/api/tasks/999999")
    assert res.status_code == 404


def test_update_task():
    created = client.post("/api/tasks", json={"title": "To Update"})
    task_id = created.get_json()["id"]

    res = client.put(f"/api/tasks/{task_id}", json={"title": "Updated Title"})
    assert res.status_code == 200
    assert res.get_json()["title"] == "Updated Title"


def test_delete_task():
    created = client.post("/api/tasks", json={"title": "To Delete"})
    task_id = created.get_json()["id"]

    res = client.delete(f"/api/tasks/{task_id}")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Deleted"
