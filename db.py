import sqlite3
from contextlib import contextmanager

DB_NAME = "tasks.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def init_db():
    with get_connection() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                due_date TEXT,
                status TEXT,
                created_at TEXT
            )
            """
        )
        conn.commit()


def row_to_task(r):
    return {
        "id": r["id"],
        "title": r["title"],
        "description": r["description"],
        "due_date": r["due_date"],
        "status": r["status"],
        "created_at": r["created_at"],
    }
