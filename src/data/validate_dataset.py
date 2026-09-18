"""Validate JSONL records used throughout the pipeline."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = {"id", "question", "answer", "evidence"}


def validate_record(record: dict[str, Any]) -> list[str]:
    errors = [f"missing field: {field}" for field in sorted(REQUIRED_FIELDS - record.keys())]
    if not isinstance(record.get("id"), str) or not record.get("id", "").strip():
        errors.append("id must be a non-empty string")
    for field in ("question", "answer"):
        if field in record and not isinstance(record[field], str):
            errors.append(f"{field} must be a string")
    evidence = record.get("evidence")
    if evidence is not None and (not isinstance(evidence, list) or not evidence):
        errors.append("evidence must be a non-empty list")
    return errors


def validate_jsonl(path: str | Path) -> list[str]:
    errors: list[str] = []
    for number, line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(), start=1):
        try:
            record = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {number}: invalid JSON ({exc.msg})")
            continue
        errors.extend(f"line {number}: {error}" for error in validate_record(record))
    return errors
