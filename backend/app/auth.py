import jwt
import time
from typing import Optional
from fastapi import HTTPException, Header
from .config import USERS

SECRET_KEY = "medibot-secret-key-change-in-production"


def create_token(username: str, role: str) -> str:
    payload = {
        "username": username,
        "role": role,
        "exp": time.time() + 3600,
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def decode_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        if payload.get("exp", 0) < time.time():
            raise HTTPException(status_code=401, detail="Token expired")
        return payload
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")


def verify_user(username: str, password: str) -> Optional[dict]:
    user = USERS.get(username)
    if user and user["password"] == password:
        return {"username": username, "role": user["role"], "name": user["name"]}
    return None


def get_current_user(authorization: str = Header(...)) -> dict:
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Invalid authorization header")
    token = authorization.split(" ")[1]
    return decode_token(token)
