from flask import Blueprint, jsonify, request
from .storage import read_tasks, write_tasks, get_task, next_id

bp = Blueprint("api", __name__)

@bp.get("/tasks")
def list_tasks():
    return jsonify(read_tasks()), 200

@bp.get("/tasks/<int:task_id>")
def task_by_id(task_id: int):
    task = get_task(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404
    return jsonify(task), 200

@bp.post("/tasks")
def create_task():
    data = request.get_json(silent=True) or {}

    required = ["username", "title", "description", "deadline"]
    missing = [k for k in required if not data.get(k)]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400

    tasks = read_tasks()
    task = {
        "id": next_id(tasks),
        "username": data["username"],
        "title": data["title"],
        "description": data["description"],
        "deadline": data["deadline"],
    }
    tasks.append(task)
    write_tasks(tasks)
    return jsonify(task), 201

@bp.delete("/tasks/<int:task_id>")
def delete_task(task_id: int):
    tasks = read_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        return jsonify({"error": "Task not found"}), 404

    write_tasks(new_tasks)
    return jsonify({"status": "deleted", "id": task_id}), 200
