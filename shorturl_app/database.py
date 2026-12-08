import os
import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path(__file__).parent / "data" / "shorturl.db"
DATABASE_URL = os.getenv("DATABASE_PATH", str(DEFAULT_DB_PATH))


def get_connection():
    Path(DATABASE_URL).parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(DATABASE_URL)
    connection.row_factory = sqlite3.Row

    return connection


def create_tables():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_id TEXT NOT NULL UNIQUE,
            original_url TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            clicks INTEGER NOT NULL DEFAULT 0
        )
    """)

    connection.commit()
    connection.close()