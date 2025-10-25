"""
Tests for local object storage functionality.
"""

import os
from app.db.storage import save_resume

def test_save_resume_creates_file(tmp_path):
    fake_file = tmp_path / "resume.txt"
    fake_file.write_text("Sample resume")

    with open(fake_file, "rb") as f:
        path = save_resume(f, "test@example.com")

    assert os.path.exists(path)
    assert path.endswith(".txt")
