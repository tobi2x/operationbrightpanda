"""
Token helpers for generation, validation, and simple secure randoms.
These wrap around app.core.security to provide convenience shortcuts.
"""

import secrets
from app.core import security

def generate_verification_token(email: str) -> str:
    """Generates a signed token for verifying a user."""
    return security.generate_token(email)

def validate_verification_token(token: str) -> str | None:
    """Validates a token and returns decoded data if valid."""
    return security.verify_token(token)

def generate_temp_token(length: int = 32) -> str:
    """Generates a random string token."""
    return secrets.token_urlsafe(length)
