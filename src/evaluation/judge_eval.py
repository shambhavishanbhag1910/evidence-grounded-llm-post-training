"""Interfaces for external judge models; judges are injected for reproducibility."""

from collections.abc import Callable


def judge_answer(
    question: str, answer: str, evidence: list[str], judge: Callable[[str], float]
) -> float:
    prompt = f"Question: {question}\nAnswer: {answer}\nEvidence: {' '.join(evidence)}"
    score = judge(prompt)
    if not 0 <= score <= 1:
        raise ValueError("judge must return a score between 0 and 1")
    return score
