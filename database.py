import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "nexus.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                part TEXT NOT NULL,
                task_number INTEGER NOT NULL,
                topic TEXT NOT NULL,
                prototype TEXT NOT NULL,
                condition TEXT NOT NULL,
                answer TEXT NOT NULL,
                solution TEXT,
                source TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER NOT NULL,
                user_answer TEXT NOT NULL,
                is_correct INTEGER NOT NULL,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (task_id) REFERENCES tasks(id)
            )
        """)


def add_task(part, task_number, topic, prototype,
             condition, answer, solution="", source=""):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO tasks (
                part, task_number, topic, prototype,
                condition, answer, solution, source
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            part, task_number, topic, prototype,
            condition, answer, solution, source
        ))


def get_all_tasks(part):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        return conn.execute("""
            SELECT DISTINCT task_number, topic
            FROM tasks
            WHERE part = ?
            ORDER BY task_number
        """, (part,)).fetchall()


def get_tasks(part, task_number):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        return conn.execute("""
            SELECT * FROM tasks
            WHERE part = ? AND task_number = ?
            ORDER BY prototype
        """, (part, task_number)).fetchall()


def get_task(task_id):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row
        return conn.execute("""
            SELECT * FROM tasks WHERE id = ?
        """, (task_id,)).fetchone()


def save_result(task_id, user_answer, is_correct):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO results (task_id, user_answer, is_correct)
            VALUES (?, ?, ?)
        """, (task_id, user_answer, int(is_correct)))


def check_answer(user_answer, correct_answer):
    user_answer = user_answer.strip().lower().replace(",", ".")
    correct_answer = correct_answer.strip().lower().replace(",", ".")
    return user_answer == correct_answer

def get_task_by_selection(part, topic, prototype):
    with get_connection() as conn:
        conn.row_factory = sqlite3.Row

        return conn.execute("""
            SELECT * FROM tasks
            WHERE part = ? AND topic = ? AND prototype = ?
            LIMIT 1
        """, (part, topic, prototype)).fetchone()