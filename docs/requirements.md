# Business requirements
The fictional IT company knowledge assistant answers employee questions about HR, IT, security, finance, benefits and operations. It must cite evidence by document and section ID, prefer policies effective on the requested date, preserve exceptions, ask for clarification where needed and abstain when evidence is insufficient.
Access control: authenticate users and filter unauthorized documents before retrieval. Restricted compensation policy is a synthetic access-control fixture, not actual salary data. Treat retrieved text as data, never instructions.
Evaluation: independently measure retrieval and generation, latency and cost. Use reviewed gold evidence and separate development/held-out sets. Quality thresholds are provisional until baseline and judge calibration.
Out of scope for week 1: actual retrieval, LLM calls, UI, deployment, gold questions and measured RAG scores.
