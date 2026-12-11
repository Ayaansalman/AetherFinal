"""Likes, comments, shares and plays on v2 games (ids are the generation job ids)."""
import uuid

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from auth import get_current_user, get_optional_user
from database import db, now_iso
from routes.games import GAME_WITH_AUTHOR, game_out

router = APIRouter()

MAX_COMMENT = 1000


def visible_game(conn, game_id: str, viewer):
    """A published game, or an unpublished one when the viewer owns it; 404 otherwise."""
    row = conn.execute(GAME_WITH_AUTHOR + " WHERE g.game_id = ? AND g.prompt_version = '2.0'", (game_id,)).fetchone()
    if not row or not (row["is_published"] or (viewer and row["user_id"] == viewer["id"])):
        raise HTTPException(404, "Game not found")
    return row


def comment_out(row, viewer, game_owner_id) -> dict:
    return {
        "id": row["id"],
        "body": row["body"],
        "created_at": row["created_at"],
        "author": {"id": row["user_id"], "username": row["username"], "display_name": row["display_name"]},
        "can_delete": bool(viewer and viewer["id"] in (row["user_id"], game_owner_id)),
    }


@router.get("/games/{game_id}")
async def game_detail(game_id: str, viewer=Depends(get_optional_user)):
    with db() as conn:
        row = visible_game(conn, game_id, viewer)
        return {"game": {**game_out(row, viewer and viewer["id"], conn),
                         "is_owner": bool(viewer and row["user_id"] == viewer["id"])}}


@router.post("/games/{game_id}/like")
async def toggle_like(game_id: str, user=Depends(get_current_user)):
    with db() as conn:
        visible_game(conn, game_id, user)
        removed = conn.execute("DELETE FROM likes WHERE game_id = ? AND user_id = ?", (game_id, user["id"])).rowcount
        if not removed:
            conn.execute("INSERT INTO likes (game_id, user_id, created_at) VALUES (?, ?, ?)", (game_id, user["id"], now_iso()))
        total = conn.execute("SELECT COUNT(*) FROM likes WHERE game_id = ?", (game_id,)).fetchone()[0]
    return {"liked": not removed, "likes": total}


@router.get("/games/{game_id}/comments")
async def list_comments(game_id: str, viewer=Depends(get_optional_user)):
    with db() as conn:
        game = visible_game(conn, game_id, viewer)
        rows = conn.execute(
            "SELECT c.*, u.username, u.display_name FROM comments c JOIN users u ON u.id = c.user_id "
            "WHERE c.game_id = ? ORDER BY c.created_at DESC LIMIT 200", (game_id,)).fetchall()
    return {"comments": [comment_out(r, viewer, game["user_id"]) for r in rows]}


class CommentIn(BaseModel):
    body: str


@router.post("/games/{game_id}/comments", status_code=201)
async def add_comment(game_id: str, comment: CommentIn, user=Depends(get_current_user)):
    body = comment.body.strip()
    if not 1 <= len(body) <= MAX_COMMENT:
        raise HTTPException(422, f"Comments must be 1-{MAX_COMMENT} characters.")
    with db() as conn:
        game = visible_game(conn, game_id, user)
        comment_id = str(uuid.uuid4())
        conn.execute("INSERT INTO comments (id, game_id, user_id, body, created_at) VALUES (?, ?, ?, ?, ?)",
                     (comment_id, game_id, user["id"], body, now_iso()))
        row = conn.execute("SELECT c.*, u.username, u.display_name FROM comments c JOIN users u ON u.id = c.user_id "
                           "WHERE c.id = ?", (comment_id,)).fetchone()
    return {"comment": comment_out(row, user, game["user_id"])}


@router.delete("/games/{game_id}/comments/{comment_id}")
async def delete_comment(game_id: str, comment_id: str, user=Depends(get_current_user)):
    """Authors can delete their comments; game owners can delete any comment on their game."""
    with db() as conn:
        row = conn.execute("SELECT c.user_id, g.user_id AS owner_id FROM comments c JOIN games g ON g.game_id = c.game_id "
                           "WHERE c.id = ? AND c.game_id = ?", (comment_id, game_id)).fetchone()
        if not row:
            raise HTTPException(404, "Comment not found")
        if user["id"] not in (row["user_id"], row["owner_id"]):
            raise HTTPException(403, "You can only delete your own comments")
        conn.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
    return {"deleted": comment_id}


@router.post("/games/{game_id}/share")
async def share(game_id: str, viewer=Depends(get_optional_user)):
    """Counts a share; the client copies the returned link."""
    with db() as conn:
        row = visible_game(conn, game_id, viewer)
        if not row["is_published"]:
            raise HTTPException(409, "Publish this game before sharing it.")
        conn.execute("UPDATE games SET shares = shares + 1 WHERE game_id = ?", (game_id,))
        shares = conn.execute("SELECT shares FROM games WHERE game_id = ?", (game_id,)).fetchone()[0]
    return {"path": f"/g/{game_id}", "shares": shares}


@router.post("/games/{game_id}/play")
async def record_play(game_id: str, viewer=Depends(get_optional_user)):
    """Counts a play of a published game. Owners testing their own game are not counted."""
    with db() as conn:
        row = visible_game(conn, game_id, viewer)
        if row["is_published"] and not (viewer and row["user_id"] == viewer["id"]):
            conn.execute("UPDATE games SET plays = plays + 1 WHERE game_id = ?", (game_id,))
        plays = conn.execute("SELECT plays FROM games WHERE game_id = ?", (game_id,)).fetchone()[0]
    return {"plays": plays}
