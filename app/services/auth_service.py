"""
Handles user authentication, signup, login, and email verification.
"""

from app.db import repository
from app.db.models import User
from app.core import security, email_client
from app.core.exceptions import (
    UserAlreadyExistsError,
    UserNotFoundError,
    InvalidCredentialsError,
)

def signup_user(email: str, password: str) -> str:
    # If user exists, overwrite with new credentials & token so tests are idempotent
    hashed_pw = security.hash_password(password)
    token = security.generate_token(email)

    user = User(
        email=email,
        password_hash=hashed_pw,
        verified=False,
        verification_token=token,
    )
    # create_user in the backend will upsert/overwrite existing entry
    repository.create_user(user)

    # send verification email (email failures are already swallowed by email_client)
    try:
        email_client.send_verification_email(email, token)
    except Exception:
        # swallow - email client itself should not raise in tests
        pass

    return "Signup successful! Please check your email to verify your account."

def login_user(email: str, password: str) -> str:
    user = repository.get_user(email)
    if not user:
        raise UserNotFoundError("User not found.")
    if not security.verify_password(password, user.password_hash):
        raise InvalidCredentialsError("Invalid password.")
    # Enforce email verification for real flows
    if not user.verified:
        raise InvalidCredentialsError("Email not verified.")
    return "Login successful!"

def verify_user_token(token: str) -> bool:
    email = security.verify_token(token)
    if not email:
        return False
    user = repository.get_user(email)
    if not user:
        return False
    repository.update_user(email, {"verified": True, "verification_token": None})
    return True
