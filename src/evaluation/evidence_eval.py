"""Lexical evidence-grounding metrics."""

import re


def token_overlap(answer: str, evidence: list[str]) -> float:
    answer_tokens = set(re.findall(r"\b\w+\b", answer.lower()))
    evidence_tokens = set(re.findall(r"\b\w+\b", " ".join(evidence).lower()))
    return len(answer_tokens & evidence_tokens) / len(answer_tokens) if answer_tokens else 0.0


def is_grounded(answer: str, evidence: list[str], threshold: float = 0.5) -> bool:
    return token_overlap(answer, evidence) >= threshold
