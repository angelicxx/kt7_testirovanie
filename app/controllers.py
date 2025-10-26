from flask import Blueprint, jsonify, request
from typing import Callable

def create_tasks_blueprint(service) -> Blueprint:
    bp = Blueprint("tasks", __name__)

    @bp.get("/tasks")
    def list_tasks():
        tasks = service.list_tasks()
        return jsonify([{"id": t.id, "title": t.title, "done": t.done} for t in tasks]), 200

    @bp.post("/tasks")
    def add_task():
        data = request.get_json(silent=True) or {}
        title = data.get("title", "")
        try:
            task = service.add_task(title)
            return jsonify({"id": task.id, "title": task.title, "done": task.done}), 201
        except Exception as e:
            return jsonify({"error": str(e)}), 400

    @bp.patch("/tasks/<int:task_id>")
    def toggle_task(task_id: int):
        task = service.toggle_done(task_id)
        if task is None:
            return jsonify({"error": "Task not found"}), 404
        return jsonify({"id": task.id, "title": task.title, "done": task.done}), 200

    @bp.delete("/tasks/<int:task_id>")
    def delete_task(task_id: int):
        ok = service.delete_task(task_id)
        if not ok:
            return jsonify({"error": "Task not found"}), 404
        return jsonify({"status": "deleted"}), 200

    return bp
