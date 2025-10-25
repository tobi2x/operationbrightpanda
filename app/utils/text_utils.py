"""
Small text processing helpers for cleaning or normalizing strings.
"""

import re

def clean_text(text: str) -> str:
    """Removes extra whitespace and normalizes newlines."""
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def extract_keywords(text: str, n: int = 5) -> list[str]:
    """Naive keyword extraction by word frequency (mock version)."""
    words = re.findall(r"\b[a-zA-Z]{4,}\b", text.lower())
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return sorted(freq, key=freq.get, reverse=True)[:n]
