# Roadmap

1. Create 8 seed Markdown policy documents with stable IDs, including old/current leave policy, probation exceptions, remote work, VPN, security and expenses. Expand to 40 documents later.
2. Create a reviewed gold dataset with question, reference answer, evidence section IDs, category, answerability and split. Start with 20 cases, expand to 100.
3. Implement ingestion, chunking and baseline dense retrieval using sentence-transformers and ChromaDB.
4. Implement a configurable LLM generator with citations and abstention (Ollama or OpenAI).
5. Implement precision@k, recall@k, MRR and tests from scratch.
6. Integrate RAGAS and calibrate judge scores against human labels.
7. Analyze failures and compare chunking, top-k, hybrid retrieval and reranking on development data.
8. Integrate DeepEval regression checks and pytest; run held-out evaluation and report measured results.
9. Add API/UI and CI after core evaluation is stable.

Do not tune on held-out data. Record latency, configuration, dataset version and cost for each experiment.
