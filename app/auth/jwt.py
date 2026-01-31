from datetime import datetime, timedelta, timezone
from jose import jwt 
from app.core.config import (SECRET_KEY, ALGORITHM,ACCESS_TOKEN_EXPIRE_MINUTES)

def create_access_token(data:dict, expires_minutes: int = 15):
    payload = data.copy()
    payload["exp"] = datetime.now(timezone.utc) + timedelta(minutes=expires_minutes)
    payload["type"] = "access"
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def create_refresh_token(data: dict, expires_days: int = 7):
    payload = data.copy()
    payload["exp"] = datetime.now(timezone.utc) + timedelta(days=expires_days)
    payload["type"] = "refresh"
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token: str):
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])