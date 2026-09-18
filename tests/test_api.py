from fastapi.testclient import TestClient

from src.api.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_generate_returns_a_traceable_citation() -> None:
    response = client.post(
        "/generate",
        json={
            "question": "Which planet is known as the Red Planet?",
            "evidence": [{"source_id": "nasa-1", "text": "Mars is known as the Red Planet."}],
        },
    )
    assert response.status_code == 200
    assert response.json()["citations"][0]["source_id"] == "nasa-1"


def test_generate_requires_evidence() -> None:
    response = client.post("/generate", json={"question": "What is Mars?"})
    assert response.status_code == 422
