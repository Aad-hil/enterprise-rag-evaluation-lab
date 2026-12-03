# Enterprise RAG Evaluation Lab
A learning-first project simulating an internal IT company knowledge assistant. Primary goal: measure and improve RAG quality.

## Current status
Week 1 data foundation implemented: 40 fictional Markdown policies, 160 stable section IDs, corpus manifest and validation tests. See [requirements](docs/requirements.md), [corpus guide](data/raw/README.md) and [roadmap](ROADMAP.md). No retrieval pipeline or measured evaluation results yet.

## Getting started
Python 3.11+:
```bash
python -m venv .venv
# Activate your virtual environment, then:
python -m pip install -e '.[dev]'
python -m pytest -q
```
Read AGENTS.md before implementation. Next: Week 2 baseline RAG. Planned stack: sentence-transformers, ChromaDB, Ollama or OpenAI, RAGAS, DeepEval, pytest. Add dependencies incrementally. Never commit secrets or real employee data.
