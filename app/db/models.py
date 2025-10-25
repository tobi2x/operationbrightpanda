"""
Defines data models for users, profiles, and jobs.
These are Pydantic models — strongly typed and ready for a real DB later.
"""

from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List, Dict

class User(BaseModel):
    email: EmailStr
    password_hash: str
    verified: bool = False
    verification_token: Optional[str] = None
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class Profile(BaseModel):
    email: EmailStr
    resume_path: Optional[str] = None
    answers: Optional[Dict[str, str]] = None


class Job(BaseModel):
    title: str
    company: str
    location: Optional[str] = None
    apply_link: Optional[str] = None
    description: Optional[str] = None


class JobMatch(BaseModel):
    email: EmailStr
    matches: List[Job]
