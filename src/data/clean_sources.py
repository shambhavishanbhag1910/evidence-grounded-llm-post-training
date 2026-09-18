"""Source text normalization utilities."""

import re


def clean_text(text: str) -> str:
    """Normalize whitespace while preserving paragraph boundaries."""
    return re.sub(r"[ \t]+", " ", re.sub(r"\n{3,}", "\n\n", text)).strip()
