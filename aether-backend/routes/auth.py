"""Sign up, log in and session restore."""
import re
import uuid
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel

from auth import create_access_token, get_current_user, hash_password, public_user, verify_password
from database import db, now_iso

router = APIRouter()

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
USERNAME_RE = re.compile(r"^[A-Za-z0-9_]{3,20}$")


class SignupRequest(BaseModel):
    email: str
    username: str
    password: str
    display_name: Optional[str] = None


class LoginRequest(BaseModel):
    # Email or username
    identifier: str
    password: str


def validate_signup(req: SignupRequest) -> dict:
    """Returns a field -> message dict; empty when everything is valid."""
    errors = {}
    email = req.email.strip()
    if not EMAIL_RE.match(email) or len(email) > 254:
        errors["email"] = "Enter a valid email address."
    if not USERNAME_RE.match(req.username.strip()):
        errors["username"] = "Username must be 3-20 characters: letters, numbers or underscores."
    password = req.password
    if len(password) < 8:
        errors["password"] = "Password must be at least 8 characters."
    elif len(password.encode("utf-8")) > 72:
        errors["password"] = "Password must be at most 72 bytes."
    elif not (re.search(r"[A-Za-z]", password) and re.search(r"\d", password)):
        errors["password"] = "Password must contain at least one letter and one number."
    if req.display_name is not None and len(req.display_name.strip()) > 40:
        errors["display_name"] = "Display name must be at most 40 characters."
    return errors


def session_response(row) -> dict:
    return {**create_access_token(row["id"]), "user": public_user(row)}


@router.post("/signup", status_code=status.HTTP_201_CREATED)
async def signup(req: SignupRequest):
    errors = validate_signup(req)
    email = req.email.strip().lower()
    username = req.username.strip()
    with db() as conn:
        if "email" not in errors and conn.execute("SELECT 1 FROM users WHERE email = ?", (email,)).fetchone():
            errors["email"] = "An account with this email already exists."
        if "username" not in errors and conn.execute("SELECT 1 FROM users WHERE username = ?", (username,)).fetchone():
            errors["username"] = "This username is taken."
        if errors:
            raise HTTPException(status_code=422, detail={"message": next(iter(errors.values())), "fields": errors})
        user_id = str(uuid.uuid4())
        now = now_iso()
        conn.execute(
            "INSERT INTO users (id, email, username, display_name, password_hash, created_at, last_login) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (user_id, email, username, (req.display_name or "").strip() or username,
             hash_password(req.password), now, now),
        )
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    return session_response(row)


@router.post("/login")
async def login(req: LoginRequest):
    identifier = req.identifier.strip()
    with db() as conn:
        row = conn.execute("SELECT * FROM users WHERE email = ? OR username = ?",
                           (identifier.lower(), identifier)).fetchone()
        if not row or not verify_password(req.password, row["password_hash"]):
            raise HTTPException(status_code=401, detail="Incorrect email/username or password.")
        conn.execute("UPDATE users SET last_login = ? WHERE id = ?", (now_iso(), row["id"]))
    return session_response(row)


@router.get("/me")
async def me(user=Depends(get_current_user)):
    return {"user": user}
