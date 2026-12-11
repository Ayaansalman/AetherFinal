"""
SQLite storage for accounts and social data.

Everything lives in the same SQLite file as the generation jobs (data/app.db,
or AETHER_DB_PATH). Routes run plain SQL through `connect()`; there is no
ORM or data-access layer on purpose.

Tables
  users     accounts (bcrypt password hashes)
  games     generation jobs; created by services.job_store, which also adds
            the user_id / title / is_published / plays / shares columns
  likes     one row per (game, user)
  comments  comments on games
"""
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone

from services.event_store import init_event_store
from services.job_store import get_db_path, init_job_store

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id            TEXT PRIMARY KEY,
    email         TEXT NOT NULL UNIQUE COLLATE NOCASE,
    username      TEXT NOT NULL UNIQUE COLLATE NOCASE,
    display_name  TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    created_at    TEXT NOT NULL,
    last_login    TEXT
);

CREATE TABLE IF NOT EXISTS likes (
    game_id    TEXT NOT NULL REFERENCES games(game_id) ON DELETE CASCADE,
    user_id    TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    created_at TEXT NOT NULL,
    PRIMARY KEY (game_id, user_id)
);

CREATE TABLE IF NOT EXISTS comments (
    id         TEXT PRIMARY KEY,
    game_id    TEXT NOT NULL REFERENCES games(game_id) ON DELETE CASCADE,
    user_id    TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    body       TEXT NOT NULL,
    created_at TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_comments_game ON comments(game_id, created_at);
CREATE INDEX IF NOT EXISTS idx_likes_user ON likes(user_id);
"""


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def connect() -> sqlite3.Connection:
    """Open a connection to the app database. Use it as a context manager to commit."""
    conn = sqlite3.connect(str(get_db_path()), timeout=30.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA busy_timeout=5000")
    conn.execute("PRAGMA foreign_keys=ON")
    return conn


def init_db() -> None:
    """Create every table (games first, since likes/comments reference it)."""
    init_job_store()
    init_event_store()
    conn = connect()
    try:
        with conn:
            conn.executescript(SCHEMA)
    finally:
        conn.close()


@contextmanager
def db():
    """`with db() as conn:` commits on success, rolls back on error, always closes."""
    conn = connect()
    try:
        with conn:
            yield conn
    finally:
        conn.close()
