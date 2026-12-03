# Enterprise RAG Evaluation Lab

A learning-first project simulating an internal IT company knowledge assistant. The primary goal is to measure and improve RAG quality rather than simply build a chatbot.

## Data
Synthetic HR, IT, security, finance, benefits and operations documents. Target: 40 documents and 100 human-reviewed evaluation cases, with version conflicts, exceptions, unanswerable queries and adversarial cases. No real company data.

## Planned stack
Python 3.11+, sentence-transformers, ChromaDB, Ollama or OpenAI, RAGAS, DeepEval, pytest. Start simple; add dependencies when needed.

## Getting started
```bash
python -m venv .venv
# Activate your virtual environment, then:
python -m pip install -e '.[dev]'
python -m pytest
```

Read AGENTS.md and ROADMAP.md before implementation. Start with milestone 1. No RAG pipeline or measured evaluation results exist yet.
