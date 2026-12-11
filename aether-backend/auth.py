"""Password hashing, JWT tokens and the FastAPI dependencies that read them."""
import logging
import os
from datetime import datetime, timedelta, timezone
from typing import Any, Dict, Optional

import jwt
from dotenv import load_dotenv
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from passlib.context import CryptContext

from database import db

load_dotenv()

log = logging.getLogger("aether.auth")

JWT_ALGORITHM = "HS256"
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# TODO(final build): remove this fixed development secret and require JWT_SECRET in .env.
# It is only acceptable while Aether is a team-only prototype: anyone who reads
# this file can forge login tokens.
DEV_JWT_SECRET = "aether-prototype-dev-secret-change-before-final-build"
_warned = False


def jwt_secret() -> str:
    """JWT_SECRET from .env when set, otherwise the fixed development secret above."""
    global _warned
    secret = os.getenv("JWT_SECRET", "").strip()
    if secret:
        return secret
    if not _warned:
        _warned = True
        log.warning("JWT_SECRET is not set; using the built-in development secret (prototype only).")
    return DEV_JWT_SECRET


def token_lifetime() -> timedelta:
    try:
        minutes = int(os.getenv("JWT_EXPIRE_MINUTES", "60"))
    except ValueError:
        minutes = 60
    return timedelta(minutes=max(minutes, 1))


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(password: str, password_hash: str) -> bool:
    try:
        return pwd_context.verify(password, password_hash)
    except (ValueError, TypeError):
        return False


def create_access_token(user_id: str) -> Dict[str, Any]:
    now = datetime.now(timezone.utc)
    expires = now + token_lifetime()
    token = jwt.encode({"sub": user_id, "iat": now, "exp": expires}, jwt_secret(), algorithm=JWT_ALGORITHM)
    return {"token": token, "expires_at": expires.isoformat()}


def public_user(row) -> Dict[str, Any]:
    return {
        "id": row["id"],
        "username": row["username"],
        "display_name": row["display_name"],
        "email": row["email"],
        "created_at": row["created_at"],
    }


def _unauthorized(detail: str) -> HTTPException:
    return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=detail,
                         headers={"WWW-Authenticate": "Bearer"})


def _user_from_token(token: str) -> Dict[str, Any]:
    try:
        payload = jwt.decode(token, jwt_secret(), algorithms=[JWT_ALGORITHM])
    except jwt.ExpiredSignatureError:
        raise _unauthorized("Your session has expired. Please log in again.")
    except jwt.PyJWTError:
        raise _unauthorized("Could not validate credentials")
    with db() as conn:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (payload.get("sub"),)).fetchone()
    if not row:
        raise _unauthorized("Account no longer exists")
    return public_user(row)


_bearer = HTTPBearer(auto_error=False)


def get_current_user(credentials: Optional[HTTPAuthorizationCredentials] = Depends(_bearer)) -> Dict[str, Any]:
    """Require a valid token; returns the user (id, username, display_name, email)."""
    if not credentials:
        raise _unauthorized("Log in to do this")
    return _user_from_token(credentials.credentials)


def get_optional_user(credentials: Optional[HTTPAuthorizationCredentials] = Depends(_bearer)) -> Optional[Dict[str, Any]]:
    """The user when a valid token is sent, otherwise None (never raises)."""
    if not credentials:
        return None
    try:
        return _user_from_token(credentials.credentials)
    except HTTPException:
        return None
