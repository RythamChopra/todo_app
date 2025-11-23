import logging
from datetime import datetime

from flask import Flask, jsonify, request, render_template

from db import init_db, get_connection, row_to_task

# ---------- Logging ----------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Initialize DB once at startup (Flask 3 safe)
with app.app_context():
    init_db()


# ---------- Error Handlers ----------
@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    logger.exception("Internal server error: %s", error)
    return jsonify({"error": "Internal server error"}), 500


# ---------- TEMPLATES ----------
@app.route("/")
def home():
    # Renders tasks.html which uses JS to call the APIs
    return render_template("tasks.html")


# ---------- API: CRUD TASKS ----------
@app.route("/api/tasks", methods=["GET"])
def get_tasks():
    logger.info("GET /api/tasks")
    try:
        with get_connection() as conn:
            rows = conn.execute("SELECT * FROM tasks").fetchall()
            tasks = [row_to_task(r) for r in rows]
        return jsonify(tasks), 200
    except Exception as exc:
        logger.exception("Failed to fetch tasks: %s", exc)
        return jsonify({"error": "Could not fetch tasks"}), 500


@app.route("/api/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    logger.info("GET /api/tasks/%s", task_id)
    try:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
        if row is None:
            return jsonify({"error": "Task not found"}), 404
        return jsonify(row_to_task(row)), 200
    except Exception as exc:
        logger.exception("Failed to fetch task %s: %s", task_id, exc)
        return jsonify({"error": "Could not fetch task"}), 500


@app.route("/api/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True) or {}
    logger.info("POST /api/tasks payload=%s", data)

    title = data.get("title")
    if not title:
        return jsonify({"error": "Title required"}), 400

    description = data.get("description", "")
    due_date = data.get("due_date", "")
    status = data.get("status", "pending")
    created_at = datetime.utcnow().isoformat()

    try:
        with get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO tasks (title, description, due_date, status, created_at)
                VALUES (?, ?, ?, ?, ?)
                """,
                (title, description, due_date, status, created_at),
            )
            conn.commit()
            new_id = cursor.lastrowid
            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?", (new_id,)
            ).fetchone()
        return jsonify(row_to_task(row)), 201
    except Exception as exc:
        logger.exception("Failed to create task: %s", exc)
        return jsonify({"error": "Could not create task"}), 500


@app.route("/api/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    data = request.get_json(silent=True) or {}
    logger.info("PUT /api/tasks/%s payload=%s", task_id, data)

    try:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
            if not row:
                return jsonify({"error": "Task not found"}), 404

            old = row_to_task(row)
            title = data.get("title", old["title"])
            description = data.get("description", old["description"])
            due_date = data.get("due_date", old["due_date"])
            status = data.get("status", old["status"])

            conn.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?, due_date = ?, status = ?
                WHERE id = ?
                """,
                (title, description, due_date, status, task_id),
            )
            conn.commit()

            updated = conn.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
        return jsonify(row_to_task(updated)), 200
    except Exception as exc:
        logger.exception("Failed to update task %s: %s", task_id, exc)
        return jsonify({"error": "Could not update task"}), 500


@app.route("/api/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    logger.info("DELETE /api/tasks/%s", task_id)
    try:
        with get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?", (task_id,)
            ).fetchone()
            if not row:
                return jsonify({"error": "Task not found"}), 404

            conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
            conn.commit()
        return jsonify({"message": "Deleted"}), 200
    except Exception as exc:
        logger.exception("Failed to delete task %s: %s", task_id, exc)
        return jsonify({"error": "Could not delete task"}), 500


if __name__ == "__main__":
    app.run(debug=True)
