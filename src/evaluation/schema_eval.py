"""Response-shape validation metrics."""

from pydantic import ValidationError

from src.api.schemas import GenerationResponse


def schema_is_valid(payload: object) -> bool:
    try:
        GenerationResponse.model_validate(payload)
    except ValidationError:
        return False
    return True
