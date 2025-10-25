"""
Authentication routes: signup, login, verify
"""

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr
from app.services import auth_service
from app.core.exceptions import UserAlreadyExistsError, UserNotFoundError, InvalidCredentialsError

router = APIRouter(tags=["Auth"])


class SignupIn(BaseModel):
    email: EmailStr
    password: str


class LoginIn(BaseModel):
    email: EmailStr
    password: str


@router.post("/signup", status_code=status.HTTP_201_CREATED)
def signup(payload: SignupIn):
    """
    Registers a new user and sends verification email.
    Expects JSON: {"email": "...", "password": "..."}
    """
    try:
        message = auth_service.signup_user(payload.email, payload.password)
        return {"message": message}
    except UserAlreadyExistsError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/login")
def login(payload: LoginIn):
    """
    Authenticates an existing user.
    Expects JSON: {"email": "...", "password": "..."}
    """
    try:
        message = auth_service.login_user(payload.email, payload.password)
        return {"message": message}
    except (UserNotFoundError, InvalidCredentialsError) as e:
        raise HTTPException(status_code=401, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/verify")
def verify(token: str):
    """
    Verifies a user's email by token.
    """
    try:
        success = auth_service.verify_user_token(token)
        if success:
            return {"message": "Email verified successfully."}
        return {"error": "Invalid or expired token."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
