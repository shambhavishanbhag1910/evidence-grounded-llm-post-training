"""Aggregate core metrics for a collection of predictions."""

from collections.abc import Iterable

from src.evaluation.evidence_eval import token_overlap
from src.evaluation.task_metrics import exact_match


def benchmark(rows: Iterable[dict[str, object]]) -> dict[str, float]:
    items = list(rows)
    if not items:
        raise ValueError("benchmark requires at least one row")
    return {
        "exact_match": sum(
            exact_match(str(row["prediction"]), str(row["reference"])) for row in items
        )
        / len(items),
        "evidence_overlap": sum(
            token_overlap(str(row["prediction"]), list(row["evidence"])) for row in items
        )
        / len(items),
    }
