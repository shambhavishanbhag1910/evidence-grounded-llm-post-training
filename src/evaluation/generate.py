"""Programmatic wrapper around the local grounded-generation baseline."""

from src.api.main import generate
from src.api.schemas import GenerationRequest


def generate_answer(request: GenerationRequest):
    return generate(request)
