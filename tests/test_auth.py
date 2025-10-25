"""
Tests for authentication routes and auth service.
Covers signup, login, and email verification logic.
"""

import json
import pytest
from fastapi.testclient import TestClient
from app.main import app
from pathlib import Path

client = TestClient(app)

@pytest.fixture
def test_user():
    return {"email": "test@example.com", "password": "Secret123!"}


def test_signup_creates_new_user(test_user):
    res = client.post("/auth/signup", json=test_user)

    assert res.status_code in (200, 201)
    data = res.json()
    assert "message" in data
    assert "Please check your email" in data["message"]


def test_signup_missing_fields():
    res = client.post("/auth/signup", json={"email": ""})
    # FastAPI returns 422 for request validation errors on request body
    assert res.status_code == 422


def test_login_with_valid_credentials(test_user):
    # Ensure signup occurred (idempotent on backend)
    res = client.post("/auth/signup", json=test_user)
    assert res.status_code in (200, 201)

    # Read verification token from local backend store and verify the user
    users_file = Path("app/data/users.json")
    users = json.loads(users_file.read_text(encoding="utf-8"))
    token = users.get(test_user["email"], {}).get("verification_token")
    assert token, "verification token not found in users.json"
    vres = client.get(f"/auth/verify?token={token}")
    assert vres.status_code in (200, 400)

    # Now login should succeed
    res = client.post("/auth/login", json=test_user)
    assert res.status_code == 200
    assert "Login successful" in res.json()["message"]


def test_login_with_invalid_password(test_user):
    res = client.post("/auth/login", json={"email": test_user["email"], "password": "wrong"})
    assert res.status_code in (400, 401, 401)


def test_verification_token_endpoint():
    res = client.get("/auth/verify?token=fake-token")
    # Even for fake token, the app should respond gracefully
    assert res.status_code in (200, 400)
