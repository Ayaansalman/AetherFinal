"""Accounts: SQLite users table, bcrypt passwords, JWT sessions."""
import sqlite3

import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("AETHER_DB_PATH", str(tmp_path / "app.db"))
    monkeypatch.setenv("JWT_SECRET", "test-secret-for-accounts")
    with TestClient(app) as value:
        yield value


def signup(client, email="ada@example.com", username="ada", password="secret123", **extra):
    return client.post("/api/auth/signup", json={"email": email, "username": username, "password": password, **extra})


def auth(token):
    return {"Authorization": f"Bearer {token}"}


def test_tables_exist(client, tmp_path):
    conn = sqlite3.connect(tmp_path / "app.db")
    tables = {r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    assert {"users", "games", "likes", "comments"} <= tables
    columns = {r[1] for r in conn.execute("PRAGMA table_info(games)")}
    assert {"user_id", "title", "is_published", "published_at", "plays", "shares"} <= columns


def test_signup_login_and_restore(client, tmp_path):
    res = signup(client, display_name="Ada L")
    assert res.status_code == 201
    body = res.json()
    assert body["user"]["username"] == "ada" and body["user"]["display_name"] == "Ada L"
    assert "password_hash" not in body["user"]
    stored = sqlite3.connect(tmp_path / "app.db").execute("SELECT password_hash FROM users").fetchone()[0]
    assert stored.startswith("$2") and "secret123" not in stored  # bcrypt

    me = client.get("/api/auth/me", headers=auth(body["token"]))
    assert me.status_code == 200 and me.json()["user"]["email"] == "ada@example.com"

    for identifier in ("ada@example.com", "ADA@example.com", "ada"):
        res = client.post("/api/auth/login", json={"identifier": identifier, "password": "secret123"})
        assert res.status_code == 200, identifier
    assert client.post("/api/auth/login", json={"identifier": "ada", "password": "wrong1234"}).status_code == 401
    assert client.post("/api/auth/login", json={"identifier": "nobody", "password": "secret123"}).status_code == 401


@pytest.mark.parametrize("field,payload", [
    ("email", {"email": "not-an-email"}),
    ("username", {"username": "a"}),
    ("username", {"username": "has space"}),
    ("password", {"password": "short1"}),
    ("password", {"password": "lettersonly"}),
    ("password", {"password": "12345678"}),
    ("password", {"password": "a1" * 40}),
])
def test_signup_validation(client, field, payload):
    res = signup(client, **{**{"email": "x@example.com", "username": "valid_name", "password": "secret123"}, **payload})
    assert res.status_code == 422
    assert field in res.json()["detail"]["fields"]


def test_duplicates_rejected(client):
    assert signup(client).status_code == 201
    dup_email = signup(client, email="ADA@example.com", username="other")
    assert dup_email.status_code == 422 and "email" in dup_email.json()["detail"]["fields"]
    dup_name = signup(client, email="new@example.com", username="ADA")
    assert dup_name.status_code == 422 and "username" in dup_name.json()["detail"]["fields"]


def test_bad_and_expired_tokens(client):
    assert client.get("/api/auth/me").status_code == 401
    assert client.get("/api/auth/me", headers=auth("garbage")).status_code == 401
    import jwt
    from datetime import datetime, timedelta, timezone
    token = signup(client).json()["token"]
    sub = jwt.decode(token, "test-secret-for-accounts", algorithms=["HS256"])["sub"]
    expired = jwt.encode({"sub": sub, "exp": datetime.now(timezone.utc) - timedelta(minutes=1)},
                         "test-secret-for-accounts", algorithm="HS256")
    res = client.get("/api/auth/me", headers=auth(expired))
    assert res.status_code == 401 and "expired" in res.json()["detail"]
    other_secret = jwt.encode({"sub": sub, "exp": datetime.now(timezone.utc) + timedelta(minutes=5)}, "nope", algorithm="HS256")
    assert client.get("/api/auth/me", headers=auth(other_secret)).status_code == 401


def test_update_display_name(client):
    token = signup(client).json()["token"]
    res = client.patch("/api/users/me", json={"display_name": "  Countess  "}, headers=auth(token))
    assert res.status_code == 200 and res.json()["user"]["display_name"] == "Countess"


def test_existing_games_table_is_migrated(tmp_path, monkeypatch):
    path = tmp_path / "old.db"
    conn = sqlite3.connect(path)
    conn.execute("CREATE TABLE games (game_id TEXT PRIMARY KEY, prompt TEXT NOT NULL, status TEXT NOT NULL, "
                 "stage TEXT NOT NULL, attempt INTEGER NOT NULL DEFAULT 1, max_attempts INTEGER NOT NULL DEFAULT 3, "
                 "model_id TEXT DEFAULT '', prompt_version TEXT DEFAULT '1.0', created_at TEXT NOT NULL, "
                 "updated_at TEXT NOT NULL, error_code TEXT, artifact_paths TEXT DEFAULT '[]', limitations TEXT DEFAULT '[]', "
                 "qa_summary TEXT DEFAULT NULL, game_url TEXT DEFAULT NULL, spec_json TEXT DEFAULT NULL, latest_qa_json TEXT DEFAULT NULL)")
    conn.execute("INSERT INTO games (game_id, prompt, status, stage, created_at, updated_at) VALUES ('g1','p','READY','READY','t','t')")
    conn.commit(); conn.close()
    monkeypatch.setenv("AETHER_DB_PATH", str(path))
    with TestClient(app):
        pass
    conn = sqlite3.connect(path)
    row = conn.execute("SELECT game_id, user_id, is_published, plays FROM games").fetchone()
    assert row == ("g1", None, 0, 0)
