"""
Profile-related routes: resume upload, questionnaire answers
"""

from fastapi import APIRouter, UploadFile, Form, HTTPException
from pydantic import BaseModel, EmailStr
from app.services import profile_service

router = APIRouter(tags=["Profile"])


@router.post("/upload_resume")
def upload_resume(file: UploadFile, email: str = Form(...)):
    """
    Uploads a user's resume (PDF/DOCX/TXT).
    Expects multipart/form-data with file and email (form field).
    """
    try:
        message = profile_service.save_resume_for_user(file, email)
        return {"message": message}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


class Questionnaire(BaseModel):
    email: EmailStr
    answers: dict


@router.post("/answer_questions")
def answer_questions(payload: Questionnaire):
    """
    Saves user's questionnaire answers. Expects JSON { "email": "...", "answers": {...} }
    """
    try:
        message = profile_service.save_questionnaire(payload.dict())
        return {"message": message}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
