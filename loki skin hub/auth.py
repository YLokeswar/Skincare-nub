"""
Skincare Hub — Authentication Module
Handles user registration, login, and session management with SQLite + hashed passwords.
"""
import sqlite3
import hashlib
import os
import uuid

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "skincare_hub.db")


def _get_conn():
    """Get a connection to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the users table if it doesn't exist."""
    conn = _get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id   TEXT PRIMARY KEY,
            name      TEXT NOT NULL,
            email     TEXT NOT NULL UNIQUE,
            password  TEXT NOT NULL,
            age       INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def _hash_password(password: str) -> str:
    """Hash a password with SHA-256 + salt for secure storage."""
    salt = "skincare_hub_salt_2026"
    return hashlib.sha256(f"{salt}{password}".encode()).hexdigest()


def register_user(name: str, email: str, password: str, age: int) -> dict:
    """
    Register a new user.
    Returns: {"success": True/False, "message": str, "user": dict|None}
    """
    init_db()
    conn = _get_conn()

    # Check if email already exists
    existing = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    if existing:
        conn.close()
        return {"success": False, "message": "An account with this email already exists.", "user": None}

    user_id = f"USR-{uuid.uuid4().hex[:8].upper()}"
    hashed_pw = _hash_password(password)

    try:
        conn.execute(
            "INSERT INTO users (user_id, name, email, password, age) VALUES (?, ?, ?, ?, ?)",
            (user_id, name, email, hashed_pw, age),
        )
        conn.commit()
        user = {"user_id": user_id, "name": name, "email": email, "age": age}
        conn.close()
        return {"success": True, "message": "Account created successfully!", "user": user}
    except Exception as e:
        conn.close()
        return {"success": False, "message": f"Registration failed: {e}", "user": None}


def login_user(email: str, password: str) -> dict:
    """
    Authenticate a user by email + password.
    Returns: {"success": True/False, "message": str, "user": dict|None}
    """
    init_db()
    conn = _get_conn()
    hashed_pw = _hash_password(password)

    row = conn.execute(
        "SELECT * FROM users WHERE email = ? AND password = ?", (email, hashed_pw)
    ).fetchone()
    conn.close()

    if row:
        user = {"user_id": row["user_id"], "name": row["name"], "email": row["email"], "age": row["age"]}
        return {"success": True, "message": "Login successful!", "user": user}
    else:
        return {"success": False, "message": "Invalid email or password.", "user": None}


def get_user_by_id(user_id: str) -> dict | None:
    """Fetch a user by their user_id."""
    init_db()
    conn = _get_conn()
    row = conn.execute("SELECT * FROM users WHERE user_id = ?", (user_id,)).fetchone()
    conn.close()
    if row:
        return {"user_id": row["user_id"], "name": row["name"], "email": row["email"], "age": row["age"]}
    return None
