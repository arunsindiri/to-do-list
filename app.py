import os
from flask import Flask, jsonify, request, render_template
from dotenv import load_dotenv
import psycopg
from psycopg.rows import dict_row

load_dotenv()

app = Flask(__name__, template_folder="templates", static_folder="static")


def get_db_connection():
    conn = psycopg.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "todo_db"),
        user=os.getenv("DB_USER", "todo_user"),
        password=os.getenv("DB_PASSWORD", "todo_pass"),
        autocommit=True,
    )
    return conn


def init_db():
    with get_db_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS todos (
                    id SERIAL PRIMARY KEY,
                    title TEXT NOT NULL,
                    completed BOOLEAN DEFAULT FALSE,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
                """
            )


init_db()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/todos", methods=["GET"])
def get_todos():
    try:
        with get_db_connection() as conn:
            with conn.cursor(row_factory=dict_row) as cur:
                cur.execute(
                    "SELECT id, title, completed, created_at FROM todos ORDER BY created_at DESC"
                )
                todos = cur.fetchall()
        return jsonify(todos), 200
    except Exception as exc:  # pragma: no cover - simple error handling
        return jsonify({"error": str(exc)}), 500


@app.route("/api/todos", methods=["POST"])
def create_todo():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()

    if not title:
        return jsonify({"error": "Title is required"}), 400

    try:
        with get_db_connection() as conn:
            with conn.cursor(row_factory=dict_row) as cur:
                cur.execute(
                    "INSERT INTO todos (title) VALUES (%s) RETURNING id, title, completed, created_at",
                    (title,),
                )
                created = cur.fetchone()
        return jsonify(created), 201
    except Exception as exc:  # pragma: no cover - simple error handling
        return jsonify({"error": str(exc)}), 500


@app.route("/api/todos/<int:todo_id>", methods=["PATCH"])
def update_todo(todo_id):
    data = request.get_json(silent=True) or {}
    completed = data.get("completed")

    if completed is None:
        return jsonify({"error": "completed field is required"}), 400

    try:
        with get_db_connection() as conn:
            with conn.cursor(row_factory=dict_row) as cur:
                cur.execute(
                    "UPDATE todos SET completed = %s WHERE id = %s RETURNING id, title, completed, created_at",
                    (completed, todo_id),
                )
                updated = cur.fetchone()

        if not updated:
            return jsonify({"error": "Todo not found"}), 404

        return jsonify(updated), 200
    except Exception as exc:  # pragma: no cover - simple error handling
        return jsonify({"error": str(exc)}), 500


@app.route("/api/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM todos WHERE id = %s", (todo_id,))
                deleted = cur.rowcount

        if deleted == 0:
            return jsonify({"error": "Todo not found"}), 404

        return jsonify({"message": "Todo deleted"}), 200
    except Exception as exc:  # pragma: no cover - simple error handling
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
