import pytest

from src.evaluation.calibration import expected_calibration_error
from src.evaluation.evidence_eval import is_grounded, token_overlap
from src.evaluation.schema_eval import schema_is_valid
from src.evaluation.task_metrics import exact_match


def test_response_schema_validation() -> None:
    assert schema_is_valid(
        {"answer": "Mars.", "citations": [{"source_id": "s1", "quote": "Mars"}], "grounded": True}
    )
    assert not schema_is_valid({"answer": "Mars"})


def test_grounding_and_task_metrics() -> None:
    assert token_overlap("Mars is red", ["Mars is the red planet"]) > 0.5
    assert is_grounded("Mars is red", ["Mars is the red planet"])
    assert exact_match("Mars!", "mars") == 1.0


def test_calibration() -> None:
    assert expected_calibration_error([0.8, 0.2], [1, 0]) == pytest.approx(0.2)
