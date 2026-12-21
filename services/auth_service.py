import hashlib
import secrets
import sqlite3

from database.database import connection


_ITERATIONS = 200_000


def _hash_password(password: str, salt: str) -> str:
    value = hashlib.pbkdf2_hmac(
        "sha256", password.encode("utf-8"), salt.encode("ascii"), _ITERATIONS
    )
    return value.hex()


def create_user(username: str, password: str) -> tuple[bool, str]:
    username = username.strip().lower()
    if len(username) < 3:
        return False, "Username must be at least 3 characters."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    salt = secrets.token_hex(16)
    password_hash = f"{salt}${_hash_password(password, salt)}"
    try:
        with connection() as con:
            con.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, password_hash),
            )
        return True, "Account created. Please log in."
    except sqlite3.IntegrityError:
        return False, "That username is already in use."


def authenticate(username: str, password: str) -> tuple[bool, str]:
    username = username.strip().lower()
    with connection() as con:
        user = con.execute(
            "SELECT id, username, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()

    if user is None:
        return False, "Invalid username or password."

    try:
        salt, expected = user["password_hash"].split("$", 1)
        actual = _hash_password(password, salt)
    except (TypeError, ValueError):
        return False, "Invalid username or password."

    if not secrets.compare_digest(actual, expected):
        return False, "Invalid username or password."
    return True, user["username"]
