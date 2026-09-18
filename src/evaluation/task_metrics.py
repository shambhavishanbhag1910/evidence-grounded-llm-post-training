"""Task-level exact-match metric."""

import re


def normalize_answer(text: str) -> str:
    return re.sub(r"\W+", " ", text.lower()).strip()


def exact_match(prediction: str, reference: str) -> float:
    return float(normalize_answer(prediction) == normalize_answer(reference))
