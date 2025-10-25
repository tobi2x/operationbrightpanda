"""
Implements a simple JSON-based mock database.
This is a stand-in for a real persistent database.
"""

import json
import os
from pathlib import Path
from typing import Optional, Dict, Any

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR.parent / "data"
USERS_FILE = DATA_DIR / "users.json"
PROFILES_FILE = DATA_DIR / "profiles.json"


def _ensure_data_dir():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for p in (USERS_FILE, PROFILES_FILE):
        if not p.exists():
            p.write_text("{}", encoding="utf-8")


def _load_json(path: Path) -> Dict[str, Any]:
    _ensure_data_dir()
    try:
        text = path.read_text(encoding="utf-8").strip()
        if not text:
            return {}
        return json.loads(text)
    except (json.JSONDecodeError, ValueError):
        # If file is corrupt or empty, reset to empty mapping and continue
        path.write_text("{}", encoding="utf-8")
        return {}
    except FileNotFoundError:
        path.write_text("{}", encoding="utf-8")
        return {}


def _save_json(path: Path, data: Dict[str, Any]) -> None:
    _ensure_data_dir()
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


# --- Users ---
def add_user(user: Dict[str, Any]) -> None:
    users = _load_json(USERS_FILE)
    users[user["email"]] = user
    _save_json(USERS_FILE, users)


def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    users = _load_json(USERS_FILE)
    return users.get(email)


def update_user(email: str, updates: Dict[str, Any]) -> None:
    users = _load_json(USERS_FILE)
    if email not in users:
        return
    users[email].update(updates)
    _save_json(USERS_FILE, users)


# --- Profiles ---
def upsert_profile(profile: Dict[str, Any]) -> None:
    profiles = _load_json(PROFILES_FILE)
    profiles[profile["email"]] = profile
    _save_json(PROFILES_FILE, profiles)


def get_profile(email: str) -> Optional[Dict[str, Any]]:
    profiles = _load_json(PROFILES_FILE)
    return profiles.get(email)
