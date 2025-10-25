"""
General file utilities for safe paths, extension checks, and cleanup.
"""

import os
from pathlib import Path

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

def ensure_dir(path: str):
    """Ensures a directory exists."""
    os.makedirs(path, exist_ok=True)

def is_allowed_file(filename: str) -> bool:
    """Checks if a file has an allowed extension."""
    ext = Path(filename).suffix.lower()
    return ext in ALLOWED_EXTENSIONS

def get_file_size(path: str) -> int:
    """Returns file size in bytes."""
    return os.path.getsize(path) if os.path.exists(path) else 0

def remove_file(path: str):
    """Deletes a file if it exists."""
    if os.path.exists(path):
        os.remove(path)
