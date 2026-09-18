"""A dependency-light, evidence-grounded demonstration API."""

from fastapi import FastAPI, HTTPException

from src.api.schemas import Citation, GenerationRequest, GenerationResponse, HealthResponse

app = FastAPI(title="Evidence-Grounded LLM", version="0.1.0")


def _best_sentence(question: str, passages: list[str]) -> str:
    terms = {word.lower().strip(".,?!:;()") for word in question.split() if len(word) > 2}
    sentences = [
        sentence.strip()
        for passage in passages
        for sentence in passage.split(".")
        if sentence.strip()
    ]
    return max(sentences, key=lambda sentence: sum(term in sentence.lower() for term in terms))


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok", version=app.version)


@app.post("/generate", response_model=GenerationResponse)
def generate(request: GenerationRequest) -> GenerationResponse:
    if not request.evidence:
        raise HTTPException(status_code=422, detail="At least one evidence passage is required")
    best = _best_sentence(request.question, [item.text for item in request.evidence])
    source = next(item for item in request.evidence if best in item.text)
    return GenerationResponse(
        answer=f"Based on the provided evidence: {best.rstrip('.')}.",
        citations=[Citation(source_id=source.source_id, quote=best)],
        grounded=True,
    )
