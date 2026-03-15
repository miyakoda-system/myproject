import sqlite3
import bcrypt
import os
from contextlib import closing
from datetime import datetime


DB_PATH = "users.db"

SECRET_KEY = os.environ.get("SECRET_KEY", "")
if not SECRET_KEY:
    raise ValueError("SECRET_KEY environment variable is not set")


def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                email TEXT,
                created_at TEXT
            )
        """)
        conn.commit()


def hash_password(password: str) -> bytes:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt())


def register_user(username, password, email):
    hashed = hash_password(password)
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute(
            "INSERT INTO users (username, password, email, created_at) VALUES (?, ?, ?, ?)",
            (username, hashed, email, created_at),
        )
        conn.commit()
    return True


def login_user(username, password):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        row = conn.execute(
            "SELECT id, username, password, email FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if row and bcrypt.checkpw(password.encode(), row[2]):
        return {"id": row[0], "username": row[1], "email": row[3]}
    return None


def get_all_users():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(
            "SELECT id, username, email, created_at FROM users"
        ).fetchall()


def delete_user(user_id):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute("DELETE FROM users WHERE id = ?", (user_id,))
        conn.commit()


def update_email(username, new_email):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        conn.execute(
            "UPDATE users SET email = ? WHERE username = ?",
            (new_email, username),
        )
        conn.commit()


def search_users(keyword):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(
            "SELECT id, username, email, created_at FROM users WHERE username LIKE ?",
            (f"%{keyword}%",),
        ).fetchall()


if __name__ == "__main__":
    init_db()

    register_user("alice", "password123", "alice@example.com")
    register_user("bob", "qwerty", "bob@example.com")

    user = login_user("alice", "password123")
    print(f"Logged in: {user}")

    all_users = get_all_users()
    print(f"All users: {all_users}")
