"""
Routes for job matching and notifications
"""

from fastapi import APIRouter, HTTPException, Query
from app.services import match_service, notify_service

router = APIRouter(tags=["Job Matching"])

@router.get("/find_jobs")
def find_jobs(email: str = Query(...)):
    """
    Returns a list of matched jobs for a user.
    """
    try:
        matches = match_service.find_jobs_for_user(email)
        return {"matches": matches}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/notify")
def notify_user(payload: dict):
    """
    Sends a job notification email to a user.
    """
    try:
        email = payload.get("email")
        job = payload.get("job")
        notify_service.send_job_notification(email, job)
        return {"message": "Notification sent successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
