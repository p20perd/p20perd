import json
import pytest
from app import create_app

@pytest.fixture
def client(tmp_path, monkeypatch):
    # Χρησιμοποιούμε προσωρινό αρχείο για να μη χαλάμε τα κανονικά δεδομένα
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    tasks_file = data_dir / "tasks.json"
    tasks_file.write_text("[]", encoding="utf-8")

    import app.storage as storage
    monkeypatch.setattr(storage, "DATA_PATH", str(tasks_file))

    app = create_app()
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_get_tasks_empty(client):
    r = client.get("/tasks")
    assert r.status_code == 200
    assert r.get_json() == []


def test_create_task_and_get_by_id(client):
    payload = {
        "username": "maria",
        "title": "Study",
        "description": "Read chapter 1",
        "deadline": "2026-01-20"
    }

    r = client.post("/tasks", data=json.dumps(payload), content_type="application/json")
    assert r.status_code == 201

    created = r.get_json()
    assert created["id"] == 1

    r2 = client.get("/tasks/1")
    assert r2.status_code == 200
    assert r2.get_json()["title"] == "Study"


def test_delete_task(client):
    payload = {
        "username": "nikos",
        "title": "Task",
        "description": "Do it",
        "deadline": "2026-02-01"
    }

    client.post("/tasks", data=json.dumps(payload), content_type="application/json")

    r = client.delete("/tasks/1")
    assert r.status_code == 200
    assert r.get_json()["status"] == "deleted"

    r2 = client.get("/tasks/1")
    assert r2.status_code == 404
