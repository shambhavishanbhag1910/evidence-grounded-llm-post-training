# Evidence-Grounded LLM Post-Training

An end-to-end, reproducible scaffold for preparing evidence-grounded datasets,
post-training a causal language model, and measuring whether responses remain tied
to supplied sources.

## What works now

- A FastAPI baseline that only answers when evidence is provided, with traceable citations.
- JSONL validation, deterministic splitting, SFT/DPO example builders, and source cleaning.
- Evaluation utilities for response schema validity, exact match, evidence overlap, and calibration.
- Unit and API integration tests runnable without a model download.

## Quick start

Use a clean virtual environment with Python 3.10–3.13, then install the development
dependencies:

```bash
python -m venv .venv
.venv\\Scripts\\activate  # Windows
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m pytest
ruff check .
uvicorn src.api.main:app --reload
```

Open `http://127.0.0.1:8000/docs` to exercise the API. Training dependencies are
kept optional because PyTorch installation differs by operating system and accelerator:

```bash
python -m pip install -e ".[ml]"
```

## Dataset contract

Input data is JSONL. Every record needs `id`, `question`, `answer`, and a non-empty
`evidence` list. Each evidence item needs `source_id` and `text`. Keep source
snapshots and generated artifacts out of Git; the directory policy is in `.gitignore`.

## Project map

- `src/data`: validation and transformations
- `src/training`: training preflight and model loading utilities
- `src/evaluation`: deterministic metrics and benchmark aggregation
- `src/api`: typed service interface and runnable baseline
- `configs`: experiment defaults
- `tests`: fast, offline regression suite

## Portfolio-quality next experiment

Create a versioned source snapshot, split it by source to prevent leakage, run the
SFT/DPO preflight, log model and dataset revisions, and publish a benchmark report
with grounding/error-analysis slices. Do not describe a model as grounded solely from
the lexical baseline metric; use human review or a validated judge as well.
