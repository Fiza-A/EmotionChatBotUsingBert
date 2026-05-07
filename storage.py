import hashlib
import os
import sqlite3
from datetime import datetime
from pathlib import Path


DB_PATH = Path("mood_chatbot.db")


def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password_salt BLOB NOT NULL,
                password_hash BLOB NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS mood_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                message TEXT NOT NULL,
                emotion TEXT NOT NULL,
                confidence REAL NOT NULL,
                language TEXT NOT NULL,
                songs TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
            """
        )


def hash_password(password, salt=None):
    if salt is None:
        salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        120000,
    )
    return salt, password_hash


def create_user(username, password):
    username = username.strip().lower()
    if not username or not password:
        return False, "Username and password are required."

    salt, password_hash = hash_password(password)

    try:
        with get_connection() as connection:
            connection.execute(
                """
                INSERT INTO users (username, password_salt, password_hash, created_at)
                VALUES (?, ?, ?, ?)
                """,
                (username, salt, password_hash, datetime.utcnow().isoformat()),
            )
    except sqlite3.IntegrityError:
        return False, "That username already exists."

    return True, "Account created. You can now log in."


def authenticate_user(username, password):
    username = username.strip().lower()
    with get_connection() as connection:
        user = connection.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if user is None:
        return None

    _, password_hash = hash_password(password, user["password_salt"])
    if password_hash != user["password_hash"]:
        return None

    return {"id": user["id"], "username": user["username"]}


def save_mood_log(user_id, message, emotion, confidence, language, songs):
    song_text = "; ".join(f"{title} by {artist}" for title, artist in songs)

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO mood_logs
                (user_id, message, emotion, confidence, language, songs, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                user_id,
                message,
                emotion,
                confidence,
                language,
                song_text,
                datetime.utcnow().isoformat(),
            ),
        )


def get_mood_history(user_id, limit=10):
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT emotion, confidence, language, songs, message, created_at
            FROM mood_logs
            WHERE user_id = ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (user_id, limit),
        ).fetchall()

    return [dict(row) for row in rows]
