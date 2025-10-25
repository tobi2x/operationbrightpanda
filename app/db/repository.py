"""
Repository layer: defines clean CRUD-like operations for higher layers.
This abstracts away local file or database details.
"""

from typing import Optional
from app.db import local_backend as backend
from app.db.models import User, Profile

# --- USERS ---
def create_user(user: User):
    backend.add_user(user.model_dump())

def get_user(email: str) -> Optional[User]:
    user_data = backend.get_user_by_email(email)
    return User(**user_data) if user_data else None

def update_user(email: str, updates: dict):
    backend.update_user(email, updates)

# --- PROFILES ---
def save_profile(profile: Profile):
    backend.upsert_profile(profile.model_dump())

def get_profile(email: str) -> Optional[Profile]:
    data = backend.get_profile(email)
    return Profile(**data) if data else None
