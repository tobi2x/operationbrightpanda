"""
Future job management endpoints (e.g., scraping or admin).
Currently stubs for future extension.
"""

from fastapi import APIRouter

router = APIRouter(tags=["Jobs"])

@router.get("/list")
def list_jobs():
    """
    Returns available jobs from mock data (for testing).
    """
    return {
        "jobs": [
            {"title": "Software Engineer", "company": "TechCorp"},
            {"title": "Data Analyst", "company": "InsightCo"},
        ]
    }
