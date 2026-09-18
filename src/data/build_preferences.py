"""Create DPO-compatible preference pairs from annotated examples."""

from typing import Any


def build_preference_example(record: dict[str, Any]) -> dict[str, str]:
    rejected = record.get("rejected")
    if not isinstance(rejected, str) or not rejected.strip():
        raise ValueError("preference records require a non-empty rejected answer")
    return {"prompt": record["question"], "chosen": record["answer"], "rejected": rejected}
