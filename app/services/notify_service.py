"""
Handles sending job match notification emails.
"""

from app.core.email_client import send_email

def send_job_notification(to_email: str, job: dict):
    """Sends a notification email to user about a matched job."""
    subject = f"We found a job you might like: {job.get('title')}"
    body = f"""
Hey there!

We think you'll like this opportunity:

Title: {job.get('title')}
Company: {job.get('company')}
Apply here: {job.get('apply_link')}

Good luck!
— The AI Job Match Team
"""
    send_email(to_email, subject, body)
