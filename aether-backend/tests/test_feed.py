"""Phase 2: v2 games belong to users, QA-gated publishing, feed, My Games and thumbnails."""
import json

import pytest
from fastapi.testclient import TestClient

from main import app
from routes import platformer
from services import job_store
from services.orchestrator import get_artifacts_dir

PNG = b"\x89PNG\r\n\x1a\n" + b"0" * 32


@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("AETHER_DB_PATH", str(tmp_path / "app.db"))
    monkeypatch.setenv("AETHER_ARTIFACTS_DIR", str(tmp_path / "artifacts"))
    monkeypatch.setenv("JWT_SECRET", "feed-test-secret")
    with TestClient(app) as value:
        yield value


def account(client, name):
    res = client.post("/api/auth/signup", json={"email": f"{name}@example.com", "username": name, "password": "secret123"})
    return {"Authorization": f"Bearer {res.json()['token']}"}


def built_game(owner_headers, client, qa="PASS", status="READY", title="Crystal Grove", shot=True):
    """Create a v2 job through the API (so ownership is recorded), then mark it built."""
    async def no_run(gid, request):
        return None
    platformer_run = platformer.run
    platformer.run = no_run
    try:
        gid = client.post("/api/v2/games", json={"prompt": "A forest platformer with crystals", "mode": "fixture"},
                          headers=owner_headers).json()["game_id"]
    finally:
        platformer.run = platformer_run
    job_store.update_job(gid, status=status, stage=status, spec_json=json.dumps({"title": title, "genre": "platformer"}),
                         latest_qa_json=json.dumps({"overall": qa, "checks": []}))
    if shot:
        folder = get_artifacts_dir() / gid
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "gameplay.png").write_bytes(PNG)
    return gid


def test_generation_records_owner(client):
    ada = account(client, "ada")
    gid = built_game(ada, client)
    job = client.get(f"/api/v2/games/{gid}").json()["job"]
    assert job["user_id"] and job["qa_passed"] is True
    anon = built_game({}, client)
    assert client.get(f"/api/v2/games/{anon}").json()["job"]["user_id"] is None


def test_publish_flow_and_feed(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    good = built_game(ada, client)
    failed_qa = built_game(ada, client, qa="FAIL", status="FAILED")
    unavailable = built_game(ada, client, qa="UNAVAILABLE", status="READY_WITH_WARNINGS")

    mine = client.get("/api/me/games", headers=ada).json()["games"]
    assert [g["id"] for g in mine] == [unavailable, failed_qa, good]
    assert {g["id"]: g["qa_passed"] for g in mine} == {good: True, failed_qa: False, unavailable: False}
    assert client.get("/api/me/games", headers=bob).json()["games"] == []
    assert client.get("/api/me/games").status_code == 401

    for gid in (failed_qa, unavailable):
        assert client.patch(f"/api/me/games/{gid}", json={"is_published": True}, headers=ada).status_code == 409
    assert client.patch(f"/api/me/games/{good}", json={"is_published": True}, headers=bob).status_code == 403
    assert client.get("/api/feed").json()["games"] == []

    res = client.patch(f"/api/me/games/{good}", json={"is_published": True}, headers=ada)
    assert res.status_code == 200 and res.json()["game"]["is_published"]
    feed = client.get("/api/feed").json()["games"]
    assert len(feed) == 1
    card = feed[0]
    assert card["title"] == "Crystal Grove" and card["author"]["username"] == "ada"
    assert card["thumbnail_url"] == f"/api/games/{good}/thumbnail"
    img = client.get(card["thumbnail_url"])
    assert img.status_code == 200 and img.headers["content-type"] == "image/png" and img.content == PNG

    client.patch(f"/api/me/games/{good}", json={"is_published": False}, headers=ada)
    assert client.get("/api/feed").json()["games"] == []


def test_rename_and_delete(client):
    ada, bob = account(client, "ada"), account(client, "bob")
    gid = built_game(ada, client)
    res = client.patch(f"/api/me/games/{gid}", json={"title": "  My   Best   World "}, headers=ada)
    assert res.json()["game"]["title"] == "My Best World"
    assert client.patch(f"/api/me/games/{gid}", json={"title": "   "}, headers=ada).status_code == 422
    assert client.patch(f"/api/me/games/{gid}", json={"title": "x" * 81}, headers=ada).status_code == 422

    assert client.delete(f"/api/me/games/{gid}", headers=bob).status_code == 403
    assert client.delete(f"/api/me/games/{gid}", headers=ada).status_code == 200
    assert not (get_artifacts_dir() / gid).exists()
    assert client.get(f"/api/v2/games/{gid}").status_code == 404
    assert client.get("/api/me/games", headers=ada).json()["games"] == []
    assert client.delete(f"/api/me/games/{gid}", headers=ada).status_code == 404


def test_running_game_cannot_be_deleted(client):
    ada = account(client, "ada")
    gid = built_game(ada, client, status="TESTING", qa="PASS")
    assert client.delete(f"/api/me/games/{gid}", headers=ada).status_code == 409


def test_thumbnail_prefers_newest_screenshot_and_404s(client):
    import os, time
    ada = account(client, "ada")
    gid = built_game(ada, client)
    newer = get_artifacts_dir() / gid / "verification-1"
    newer.mkdir()
    (newer / "gameplay.png").write_bytes(PNG + b"new")
    later = time.time() + 5
    os.utime(newer / "gameplay.png", (later, later))
    assert client.get(f"/api/games/{gid}/thumbnail").content.endswith(b"new")
    no_shot = built_game(ada, client, shot=False)
    assert client.get(f"/api/games/{no_shot}/thumbnail").status_code == 404
    assert client.get("/api/games/../../etc/thumbnail").status_code == 404
    assert client.get("/api/me/games", headers=ada).json()["games"][0]["thumbnail_url"] is None


def test_popular_sort(client):
    ada = account(client, "ada")
    a, b = built_game(ada, client, title="A"), built_game(ada, client, title="B")
    for gid in (a, b):
        client.patch(f"/api/me/games/{gid}", json={"is_published": True}, headers=ada)
    job_store.update_job(a, plays=10)
    assert [g["title"] for g in client.get("/api/feed?sort=recent").json()["games"]] == ["B", "A"]
    assert [g["title"] for g in client.get("/api/feed?sort=popular").json()["games"]] == ["A", "B"]
