"""
Handles profile data such as resume upload and questionnaire answers.
"""

from app.db import repository, storage
from app.db.models import Profile
from app.core.exceptions import StorageError

def save_resume_for_user(file, email: str) -> str:
    try:
        path = storage.save_resume(file, email)
        profile = repository.get_profile(email) or Profile(email=email)
        profile.resume_path = path
        repository.save_profile(profile)
        return "Resume uploaded successfully!"
    except Exception as e:
        raise StorageError(str(e))

def save_questionnaire(payload: dict) -> str:
    email = payload.get("email")
    answers = payload.get("answers")
    if not email or not answers:
        raise ValueError("Missing email or answers in payload.")
    profile = repository.get_profile(email) or Profile(email=email)
    profile.answers = answers
    repository.save_profile(profile)
    return "Questionnaire answers saved."
