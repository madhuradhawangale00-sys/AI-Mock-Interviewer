import sqlite3
from pathlib import Path
from config.settings import DATABASE_PATH


def connection():
    con = sqlite3.connect(DATABASE_PATH)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con


def initialize():
    schema = (Path(__file__).with_name("schema.sql")).read_text(encoding="utf-8")
    with connection() as con:
        con.executescript(schema)
