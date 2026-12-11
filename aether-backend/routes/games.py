"""Generated (v2) games as user content: the public feed, My Games, publishing and thumbnails.

Games are rows of the `games` table that the v2 generator writes (prompt_version '2.0').
Only games whose browser QA passed can be published.
"""
import json
import shutil
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import FileResponse
from pydantic import BaseModel

from auth import get_current_user, get_optional_user
from database import db, now_iso
from services.orchestrator import get_artifacts_dir

router = APIRouter()

TERMINAL = ("READY", "READY_WITH_WARNINGS", "FAILED")
MAX_TITLE = 80


def qa_passed(row) -> bool:
    """True when the generator finished and the latest browser QA report passed."""
    if row["status"] not in ("READY", "READY_WITH_WARNINGS") or not row["latest_qa_json"]:
        return False
    try:
        return json.loads(row["latest_qa_json"]).get("overall") == "PASS"
    except (ValueError, AttributeError):
        return False


def spec_title(row) -> Optional[str]:
    try:
        return json.loads(row["spec_json"]).get("title") if row["spec_json"] else None
    except (ValueError, AttributeError):
        return None


def spec_genre(row) -> Optional[str]:
    try:
        return json.loads(row["spec_json"]).get("genre") if row["spec_json"] else None
    except (ValueError, AttributeError):
        return None


def thumbnail_file(game_id: str) -> Optional[Path]:
    """Newest gameplay.png the QA run saved (first run, targeted repairs or re-verifications)."""
    root = get_artifacts_dir() / game_id
    if not root.is_dir():
        return None
    shots = [p for p in [root / "gameplay.png", *root.glob("*/gameplay.png")] if p.is_file()]
    return max(shots, key=lambda p: p.stat().st_mtime) if shots else None


def game_out(row, viewer_id: Optional[str] = None, conn=None) -> dict:
    """Shape a games row (joined with users) for the API."""
    keys = row.keys()
    game_id = row["game_id"]
    likes = comments = 0
    liked = False
    if conn is not None:
        likes = conn.execute("SELECT COUNT(*) FROM likes WHERE game_id = ?", (game_id,)).fetchone()[0]
        comments = conn.execute("SELECT COUNT(*) FROM comments WHERE game_id = ?", (game_id,)).fetchone()[0]
        if viewer_id:
            liked = conn.execute("SELECT 1 FROM likes WHERE game_id = ? AND user_id = ?",
                                 (game_id, viewer_id)).fetchone() is not None
    return {
        "id": game_id,
        "title": row["title"] or spec_title(row) or "Untitled world",
        "prompt": row["prompt"],
        "genre": spec_genre(row),
        "status": row["status"],
        "qa_passed": qa_passed(row),
        "is_published": bool(row["is_published"]),
        "published_at": row["published_at"],
        "created_at": row["created_at"],
        "thumbnail_url": f"/api/games/{game_id}/thumbnail" if thumbnail_file(game_id) else None,
        "play_url": f"/g/{game_id}",
        "plays": row["plays"] or 0,
        "shares": row["shares"] or 0,
        "likes": likes,
        "comments": comments,
        "liked_by_me": liked,
        "author": {
            "id": row["user_id"],
            "username": row["username"],
            "display_name": row["display_name"],
        } if "username" in keys and row["username"] else None,
    }


GAME_WITH_AUTHOR = """
    SELECT g.*, u.username, u.display_name
    FROM games g LEFT JOIN users u ON u.id = g.user_id
"""


def owned_game(conn, game_id: str, user_id: str):
    row = conn.execute(GAME_WITH_AUTHOR + " WHERE g.game_id = ? AND g.prompt_version = '2.0'", (game_id,)).fetchone()
    if not row:
        raise HTTPException(404, "Game not found")
    if row["user_id"] != user_id:
        raise HTTPException(403, "This game belongs to someone else")
    return row


@router.get("/feed")
async def feed(sort: str = Query("recent", pattern="^(recent|popular)$"),
               limit: int = Query(24, ge=1, le=60), offset: int = Query(0, ge=0),
               viewer=Depends(get_optional_user)):
    """Published games, newest first or by likes + plays."""
    order = ("(SELECT COUNT(*) FROM likes l WHERE l.game_id = g.game_id) * 3 + g.plays DESC, g.published_at DESC"
             if sort == "popular" else "g.published_at DESC")
    with db() as conn:
        rows = conn.execute(GAME_WITH_AUTHOR + f" WHERE g.is_published = 1 ORDER BY {order} LIMIT ? OFFSET ?",
                            (limit + 1, offset)).fetchall()
        games = [game_out(r, viewer and viewer["id"], conn) for r in rows[:limit]]
    return {"games": games, "has_more": len(rows) > limit}


@router.get("/me/games")
async def my_games(user=Depends(get_current_user)):
    with db() as conn:
        rows = conn.execute(GAME_WITH_AUTHOR + " WHERE g.user_id = ? AND g.prompt_version = '2.0' "
                            # Studio remixes: list only the newest working version of each game.
                            "AND NOT EXISTS (SELECT 1 FROM games n WHERE g.root_id IS NOT NULL AND n.root_id = g.root_id "
                            "AND n.user_id = g.user_id AND n.version > g.version AND n.status != 'FAILED') "
                            "ORDER BY g.created_at DESC", (user["id"],)).fetchall()
        return {"games": [game_out(r, user["id"], conn) for r in rows]}


class GameUpdate(BaseModel):
    title: Optional[str] = None
    is_published: Optional[bool] = None


@router.patch("/me/games/{game_id}")
async def update_my_game(game_id: str, update: GameUpdate, user=Depends(get_current_user)):
    with db() as conn:
        row = owned_game(conn, game_id, user["id"])
        if update.title is not None:
            title = " ".join(update.title.split())
            if not 1 <= len(title) <= MAX_TITLE:
                raise HTTPException(422, f"Title must be 1-{MAX_TITLE} characters.")
            conn.execute("UPDATE games SET title = ? WHERE game_id = ?", (title, game_id))
        if update.is_published is True and not row["is_published"]:
            if not qa_passed(row):
                raise HTTPException(409, "Only games that passed QA can be published. Run QA again from the studio first.")
            conn.execute("UPDATE games SET is_published = 1, published_at = ? WHERE game_id = ?", (now_iso(), game_id))
        elif update.is_published is False:
            conn.execute("UPDATE games SET is_published = 0 WHERE game_id = ?", (game_id,))
        row = conn.execute(GAME_WITH_AUTHOR + " WHERE g.game_id = ?", (game_id,)).fetchone()
        return {"game": game_out(row, user["id"], conn)}


@router.delete("/me/games/{game_id}")
async def delete_my_game(game_id: str, user=Depends(get_current_user)):
    with db() as conn:
        row = owned_game(conn, game_id, user["id"])
        if row["status"] not in TERMINAL:
            raise HTTPException(409, "This game is still being generated. Delete it when it has finished.")
        conn.execute("DELETE FROM likes WHERE game_id = ?", (game_id,))
        conn.execute("DELETE FROM comments WHERE game_id = ?", (game_id,))
        conn.execute("DELETE FROM events WHERE game_id = ?", (game_id,))
        conn.execute("DELETE FROM games WHERE game_id = ?", (game_id,))
    folder = get_artifacts_dir() / game_id
    if folder.is_dir() and folder.parent == get_artifacts_dir():
        shutil.rmtree(folder, ignore_errors=True)
    return {"deleted": game_id}


@router.get("/games/{game_id}/thumbnail")
async def thumbnail(game_id: str):
    with db() as conn:
        exists = conn.execute("SELECT 1 FROM games WHERE game_id = ?", (game_id,)).fetchone()
    shot = thumbnail_file(game_id) if exists else None
    if not shot:
        raise HTTPException(404, "No QA screenshot for this game")
    return FileResponse(shot, media_type="image/png", headers={"Cache-Control": "public, max-age=300"})
