"""
Tests for job matching and notification services.
"""

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_match_jobs_returns_results():
    response = client.get("/match/find_jobs?email=test@example.com")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)
    assert "matches" in data
    assert isinstance(data["matches"], list)


def test_notification_email_sends_successfully(monkeypatch):
    sent_emails = []

    def fake_send_email(to, subject, body):
        sent_emails.append((to, subject, body))
        return True

    monkeypatch.setattr("app.services.notify_service.send_email", fake_send_email)

    payload = {
        "email": "test@example.com",
        "job": {"title": "Backend Engineer", "company": "TechCo", "apply_link": "https://example.com"}
    }

    res = client.post("/match/notify", json=payload)
    assert res.status_code == 200
    assert sent_emails, "Expected an email to be sent"
