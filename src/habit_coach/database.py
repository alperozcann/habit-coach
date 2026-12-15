import sqlite3
from datetime import date


def get_connection(db_path="habits.db"):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(conn):
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            kind TEXT NOT NULL DEFAULT 'habit'
                CHECK (kind IN ('habit', 'study'))
        );

        CREATE TABLE IF NOT EXISTS logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            habit_id INTEGER NOT NULL REFERENCES habits(id),
            day TEXT NOT NULL,
            minutes INTEGER NOT NULL DEFAULT 0,
            UNIQUE (habit_id, day)
        );
    """)
    conn.commit()


def add_habit(conn, name, kind="habit"):
    conn.execute("INSERT INTO habits (name, kind) VALUES (?, ?)", (name, kind))
    conn.commit()


def log_habit(conn, habit_id, day=None, minutes=0):
    day = day or date.today().isoformat()
    conn.execute(
        "INSERT OR REPLACE INTO logs (habit_id, day, minutes) VALUES (?, ?, ?)",
        (habit_id, day, minutes),
    )
    conn.commit()