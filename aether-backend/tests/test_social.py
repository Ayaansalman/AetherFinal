"""Phase 3: likes, comments, shares, plays and public profiles on v2 games."""
import pytest
from fastapi.testclient import TestClient

from main import app
from tests.test_feed import account, built_game


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("AETHER_DB_PATH", str(tmp_path / "app.db"))
    monkeypatch.setenv("AETHER_ARTIFACTS_DIR", str(tmp_path / "artifacts"))
    monkeypatch.setenv("JWT_SECRET", "social-test-secret")
    with TestClient(app) as value:
        yield value


def published(client, headers, **kw):
    gid = built_game(headers, client, **kw)
    assert client.patch(f"/api/me/games/{gid}", json={"is_published": True}, headers=headers).status_code == 200
    return gid


def test_unpublished_games_are_private(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    gid = built_game(ada, client)
    assert client.get(f"/api/games/{gid}").status_code == 404
    assert client.get(f"/api/games/{gid}", headers=bob).status_code == 404
    assert client.get(f"/api/games/{gid}", headers=ada).json()["game"]["is_owner"] is True
    assert client.post(f"/api/games/{gid}/like", headers=bob).status_code == 404
    assert client.post(f"/api/games/{gid}/comments", json={"body": "hi"}, headers=bob).status_code == 404
    assert client.post(f"/api/games/{gid}/share", headers=ada).status_code == 409


def test_likes_toggle(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    gid = published(client, ada)
    assert client.post(f"/api/games/{gid}/like").status_code == 401
    assert client.post(f"/api/games/{gid}/like", headers=bob).json() == {"liked": True, "likes": 1}
    assert client.post(f"/api/games/{gid}/like", headers=ada).json() == {"liked": True, "likes": 2}
    detail = client.get(f"/api/games/{gid}", headers=bob).json()["game"]
    assert detail["likes"] == 2 and detail["liked_by_me"] is True and detail["is_owner"] is False
    assert client.post(f"/api/games/{gid}/like", headers=bob).json() == {"liked": False, "likes": 1}
    assert client.get("/api/feed", headers=bob).json()["games"][0]["liked_by_me"] is False


def test_comments(client):
    ada, bob, cat = account(client, "ada"), account(client, "bob"), account(client, "cat")
    gid = published(client, ada)
    assert client.post(f"/api/games/{gid}/comments", json={"body": "  "}, headers=bob).status_code == 422
    assert client.post(f"/api/games/{gid}/comments", json={"body": "x" * 1001}, headers=bob).status_code == 422
    assert client.post(f"/api/games/{gid}/comments", json={"body": "anon"}).status_code == 401
    first = client.post(f"/api/games/{gid}/comments", json={"body": " Great jumps! "}, headers=bob).json()["comment"]
    assert first["body"] == "Great jumps!" and first["author"]["username"] == "bob" and first["can_delete"]
    second = client.post(f"/api/games/{gid}/comments", json={"body": "Too hard"}, headers=cat).json()["comment"]

    listed = client.get(f"/api/games/{gid}/comments").json()["comments"]
    assert [c["body"] for c in listed] == ["Too hard", "Great jumps!"]
    assert not any(c["can_delete"] for c in listed)
    as_bob = {c["id"]: c["can_delete"] for c in client.get(f"/api/games/{gid}/comments", headers=bob).json()["comments"]}
    assert as_bob == {first["id"]: True, second["id"]: False}

    assert client.delete(f"/api/games/{gid}/comments/{first['id']}", headers=cat).status_code == 403
    assert client.delete(f"/api/games/{gid}/comments/{first['id']}", headers=bob).status_code == 200
    assert client.delete(f"/api/games/{gid}/comments/{second['id']}", headers=ada).status_code == 200  # owner moderates
    assert client.get(f"/api/games/{gid}").json()["game"]["comments"] == 0


def test_share_and_plays(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    gid = published(client, ada)
    assert client.post(f"/api/games/{gid}/share").json() == {"path": f"/g/{gid}", "shares": 1}
    assert client.post(f"/api/games/{gid}/play").json()["plays"] == 1
    assert client.post(f"/api/games/{gid}/play", headers=bob).json()["plays"] == 2
    assert client.post(f"/api/games/{gid}/play", headers=ada).json()["plays"] == 2  # owner not counted
    card = client.get("/api/feed").json()["games"][0]
    assert card["plays"] == 2 and card["shares"] == 1 and card["play_url"] == f"/g/{gid}"


def test_public_profile(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    one, two = published(client, ada, title="One"), published(client, ada, title="Two")
    built_game(ada, client, title="Hidden")  # unpublished: not on the profile
    client.post(f"/api/games/{one}/like", headers=bob)
    client.post(f"/api/games/{two}/like", headers=bob)
    client.post(f"/api/games/{two}/play")
    client.post(f"/api/games/{two}/play")
    profile = client.get("/api/users/ada").json()
    assert profile["user"]["username"] == "ada" and "email" not in profile["user"]
    assert profile["stats"] == {"games": 2, "likes": 2, "plays": 2}
    assert {g["title"] for g in profile["games"]} == {"Two", "One"}
    assert client.get("/api/users/ADA").status_code == 200
    assert client.get("/api/users/nobody").status_code == 404
    assert client.get("/api/users/me").status_code == 401  # /me still means the logged-in account


def test_deleting_game_removes_social_rows(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    gid = published(client, ada)
    client.post(f"/api/games/{gid}/like", headers=bob)
    client.post(f"/api/games/{gid}/comments", json={"body": "nice"}, headers=bob)
    assert client.delete(f"/api/me/games/{gid}", headers=ada).status_code == 200
    from database import db
    with db() as conn:
        assert conn.execute("SELECT COUNT(*) FROM likes").fetchone()[0] == 0
        assert conn.execute("SELECT COUNT(*) FROM comments").fetchone()[0] == 0
