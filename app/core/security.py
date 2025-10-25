"""
Security utilities: password hashing, verification, and simple token creation.
"""

import bcrypt
import hashlib
from itsdangerous import URLSafeTimedSerializer
from app.core.config import settings

def hash_password(password: str) -> str:
    """Hashes a password using bcrypt."""
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode("utf-8")

def verify_password(password: str, hashed: str) -> bool:
    """Verifies password match."""
    return bcrypt.checkpw(password.encode(), hashed.encode("utf-8"))

def sha256_hash(text: str) -> str:
    """Returns SHA256 hash (used for email IDs or filenames)."""
    return hashlib.sha256(text.encode()).hexdigest()

def generate_token(data: str) -> str:
    """Generates a signed token for email verification."""
    s = URLSafeTimedSerializer(settings.SECRET_KEY)
    return s.dumps(data)

def verify_token(token: str, max_age: int = 3600 * 24) -> str | None:
    """Verifies and decodes a token. Returns original data if valid."""
    s = URLSafeTimedSerializer(settings.SECRET_KEY)
    try:
        return s.loads(token, max_age=max_age)
    except Exception:
        return None
