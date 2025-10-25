"""
SMTP email client abstraction.
Uses Python's built-in smtplib for sending messages.
"""

import smtplib
from email.message import EmailMessage
from app.core.config import settings

def send_email(to: str, subject: str, body: str):
    """Sends an email using the configured SMTP credentials.
    Respects settings.SEND_EMAILS; if False, the function returns (no-op)."""
    msg = EmailMessage()
    msg["From"] = settings.SMTP_USER
    msg["To"] = to
    msg["Subject"] = subject
    msg.set_content(body)

    if not getattr(settings, "SEND_EMAILS", False):
        # In test/dev, avoid raising SMTP errors
        print("SEND_EMAILS disabled; skipping send_email")
        return

    try:
        # Use plain SMTP + STARTTLS for common submission ports (587/2525)
        with smtplib.SMTP(settings.SMTP_SERVER, settings.SMTP_PORT, timeout=10) as smtp:
            smtp.ehlo()
            # start TLS for submission ports
            if settings.SMTP_PORT in (587, 2525):
                smtp.starttls()
                smtp.ehlo()
            smtp.login(settings.SMTP_USER, settings.SMTP_PASSWORD)
            smtp.send_message(msg)
    except Exception as e:
        # When SEND_EMAILS is enabled we want to surface errors so tests/integration
        # using Mailtrap fail loudly on misconfiguration.
        print(f"Error sending email: {e}")
        raise

def send_verification_email(to_email: str, token: str):
    """Sends a verification email with a confirmation link."""
    verify_link = f"http://localhost:8000/auth/verify?token={token}"
    body = f"""
    Hi there!

    Thanks for signing up for AI Job Match 🎯

    Please verify your email by clicking below:
    {verify_link}

    If you didn't sign up, just ignore this message.
    """
    send_email(to_email, "Verify your email - AI Job Match", body)
