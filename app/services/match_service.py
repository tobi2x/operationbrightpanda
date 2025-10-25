"""
Mock job matching service (to be replaced by LLM-based matcher later).
"""

import json, random
from app.db.models import Job

def _load_jobs() -> list[dict]:
    try:
        with open("data/jobs.json") as f:
            return json.load(f)
    except FileNotFoundError:
        # fallback mock data
        return [
            {"title": "Backend Engineer", "company": "TechCorp", "apply_link": "https://techcorp.com"},
            {"title": "Data Analyst", "company": "InsightCo", "apply_link": "https://insightco.com"},
            {"title": "AI Research Assistant", "company": "LabX", "apply_link": "https://labx.ai"},
        ]

def find_jobs_for_user(email: str) -> list[Job]:
    """Stubbed matching logic: randomly selects 2-3 jobs."""
    jobs = _load_jobs()
    sample = random.sample(jobs, k=min(3, len(jobs)))
    return [Job(**j) for j in sample]
