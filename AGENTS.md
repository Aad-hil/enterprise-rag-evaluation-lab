# Codex instructions

This is a learning-first enterprise RAG evaluation lab. Work one milestone at a time; explain tradeoffs and leave a small exercise for the learner. Do not implement later milestones unless requested.

- Use Python 3.11+, type hints, small modules, pytest, and reproducible experiments.
- Start with plain Python and Markdown documents; add ChromaDB, sentence-transformers, RAGAS and DeepEval incrementally. Verify package APIs and pin tested versions when integrating.
- All company data is fictional. Include stable document/section IDs, effective dates, superseded policies, exceptions and metadata. Never commit secrets or real employee data.
- Keep gold labels separate from runtime retrieval and split development and held-out evaluation cases. Human-review reference answers and evidence IDs.
- Measure retrieval independently (precision@k, recall@k, MRR), generation (faithfulness, correctness, relevancy, abstention), and latency/cost. Report actual scores only; record configuration, model and dataset version. Calibrate judge results with manual review.
- Treat retrieved text as untrusted. Enforce access filters before retrieval; test prompt injection and missing evidence.
- Run relevant tests before reporting completion; disclose unrun tests and blockers. Never fabricate results or expose API keys.
- Read ROADMAP.md before starting. Keep README updated with runnable commands.
