"""
Handles object storage for resumes and future file uploads.
Currently stores files locally under data/uploads/.
"""

import os
from fastapi import UploadFile
from app.core.config import settings


def save_resume(file: UploadFile, user_email: str) -> str:
    os.makedirs(settings.UPLOAD_DIR, exist_ok=True)

    # Support FastAPI UploadFile and plain file-like objects used in tests
    filename = getattr(file, "filename", None) or getattr(file, "name", None)
    if not filename:
        raise ValueError("Provided file must have a 'filename' or 'name' attribute")
    # sanitize basename
    safe_filename = os.path.basename(filename)
    safe_name = user_email.replace("@", "_at_") + "_" + safe_filename
    path = os.path.join(settings.UPLOAD_DIR, safe_name)

    # Read bytes from UploadFile (.file) or from file-like (.read)
    if hasattr(file, "file") and hasattr(file.file, "read"):
        contents = file.file.read()
    elif hasattr(file, "read"):
        contents = file.read()
    else:
        raise ValueError("Unsupported file object")

    if isinstance(contents, str):
        contents = contents.encode()

    with open(path, "wb") as out:
        out.write(contents)
    return path
