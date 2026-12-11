"""Account settings for the logged-in user."""
from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException

from auth import get_current_user, get_optional_user, public_user
from database import db

router = APIRouter()


class ProfileUpdate(BaseModel):
    display_name: str


@router.get("/me")
async def get_me(user=Depends(get_current_user)):
    return {"user": user}


@router.patch("/me")
async def update_me(update: ProfileUpdate, user=Depends(get_current_user)):
    name = update.display_name.strip()
    if not 1 <= len(name) <= 40:
        raise HTTPException(422, "Display name must be 1-40 characters.")
    with db() as conn:
        conn.execute("UPDATE users SET display_name = ? WHERE id = ?", (name, user["id"]))
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user["id"],)).fetchone()
    return {"user": public_user(row)}


@router.get("/{username}")
async def public_profile(username: str, viewer=Depends(get_optional_user)):
    """Public profile: published games plus total likes and plays across them."""
    from routes.games import GAME_WITH_AUTHOR, game_out
    with db() as conn:
        row = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if not row:
            raise HTTPException(404, "User not found")
        games = conn.execute(GAME_WITH_AUTHOR + " WHERE g.user_id = ? AND g.is_published = 1 ORDER BY g.published_at DESC",
                             (row["id"],)).fetchall()
        cards = [game_out(g, viewer and viewer["id"], conn) for g in games]
    return {
        "user": {"id": row["id"], "username": row["username"], "display_name": row["display_name"],
                 "joined_at": row["created_at"]},
        "stats": {"games": len(cards), "likes": sum(c["likes"] for c in cards), "plays": sum(c["plays"] for c in cards)},
        "games": cards,
    }
