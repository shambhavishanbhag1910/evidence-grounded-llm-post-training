import json

import pytest

from src.data.build_preferences import build_preference_example
from src.data.build_sft import build_sft_example
from src.data.split_dataset import split_records
from src.data.validate_dataset import validate_jsonl


def test_validate_jsonl_reports_bad_record(tmp_path) -> None:
    path = tmp_path / "records.jsonl"
    path.write_text(json.dumps({"id": "a", "question": "q", "answer": "a", "evidence": []}) + "\n")
    assert "evidence must be a non-empty list" in validate_jsonl(path)[0]


def test_split_is_deterministic() -> None:
    assert split_records(list(range(10)), seed=7) == split_records(list(range(10)), seed=7)


def test_build_training_examples() -> None:
    record = {
        "id": "1",
        "question": "Q?",
        "answer": "A [s1]",
        "evidence": [{"source_id": "s1", "text": "Fact."}],
        "rejected": "Wrong",
    }
    assert build_sft_example(record)["id"] == "1"
    assert build_preference_example(record)["chosen"] == "A [s1]"
    with pytest.raises(ValueError):
        build_preference_example({**record, "rejected": ""})
