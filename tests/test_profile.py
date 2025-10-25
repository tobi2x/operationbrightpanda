"""
Tests for profile endpoints: uploading resumes and saving questionnaire answers.
"""

import io
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_upload_resume(tmp_path):
    file_content = b"My fake resume content"
    file = io.BytesIO(file_content)
    file.name = "resume.txt"

    response = client.post(
        "/profile/upload_resume",
        files={"file": ("resume.txt", file, "text/plain")},
        data={"email": "test@example.com"},
    )

    assert response.status_code in (200, 201)
    assert "message" in response.json()


def test_answer_questions():
    payload = {
        "email": "test@example.com",
        "answers": {
            "preferred_role": "Software Engineer",
            "relocation": "yes",
            "experience_level": "entry"
        }
    }
    response = client.post("/profile/answer_questions", json=payload)
    assert response.status_code == 200
    assert "saved" in response.json()["message"].lower()
