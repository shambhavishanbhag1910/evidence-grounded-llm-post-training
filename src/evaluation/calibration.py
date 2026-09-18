"""Simple confidence calibration measurements."""

from collections.abc import Sequence


def expected_calibration_error(
    confidences: Sequence[float], outcomes: Sequence[int], bins: int = 10
) -> float:
    if len(confidences) != len(outcomes) or not confidences:
        raise ValueError("confidences and outcomes must be non-empty and equally sized")
    if bins < 1:
        raise ValueError("bins must be positive")
    ece = 0.0
    for index in range(bins):
        lower, upper = index / bins, (index + 1) / bins
        members = [
            i
            for i, value in enumerate(confidences)
            if lower <= value < upper or (index == bins - 1 and value == 1)
        ]
        if members:
            accuracy = sum(outcomes[i] for i in members) / len(members)
            confidence = sum(confidences[i] for i in members) / len(members)
            ece += len(members) / len(confidences) * abs(accuracy - confidence)
    return ece
