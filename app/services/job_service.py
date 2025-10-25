"""
Handles job fetching and scraping (stubbed for now).
"""

import json, os

def get_all_jobs():
    """Returns jobs from a local mock dataset."""
    path = "data/jobs.json"
    if not os.path.exists(path):
        return []
    with open(path, "r") as f:
        return json.load(f)
