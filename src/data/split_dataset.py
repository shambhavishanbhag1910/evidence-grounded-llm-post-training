"""Deterministic dataset splitting."""

import random
from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def split_records(
    records: Sequence[T], test_fraction: float = 0.2, seed: int = 42
) -> tuple[list[T], list[T]]:
    if not 0 < test_fraction < 1:
        raise ValueError("test_fraction must be between 0 and 1")
    shuffled = list(records)
    random.Random(seed).shuffle(shuffled)
    boundary = max(1, round(len(shuffled) * (1 - test_fraction))) if shuffled else 0
    return shuffled[:boundary], shuffled[boundary:]
