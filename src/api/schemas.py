from __future__ import annotations

from typing import Annotated

from pydantic import BaseModel, Field, HttpUrl, field_validator


class Evidence(BaseModel):
    source_id: Annotated[str, Field(min_length=1, max_length=128)]
    text: Annotated[str, Field(min_length=1, max_length=10_000)]
    url: HttpUrl | None = None
    title: str | None = None


class GenerationRequest(BaseModel):
    question: Annotated[str, Field(min_length=3, max_length=2_000)]
    evidence: list[Evidence] = Field(default_factory=list, max_length=20)

    @field_validator("evidence")
    @classmethod
    def unique_source_ids(cls, evidence: list[Evidence]) -> list[Evidence]:
        if len(evidence) != len({item.source_id for item in evidence}):
            raise ValueError("evidence source_id values must be unique")
        return evidence


class Citation(BaseModel):
    source_id: str
    quote: str


class GenerationResponse(BaseModel):
    answer: str
    citations: list[Citation]
    grounded: bool


class HealthResponse(BaseModel):
    status: str
    version: str
