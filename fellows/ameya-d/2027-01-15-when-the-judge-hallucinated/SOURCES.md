# SOURCES — When the Judge Hallucinated (Donor-Assistant Ep. 12, SEASON FINALE)

Primary (repo: donor-assistant):
- DECISIONS.md — D45 (online evals: Langfuse Cloud traces + scores; same judge online/offline; first finding that low scores were mostly judge errors; rejected LangSmith/MLflow-tracing/DeepEval), D46 (fix the judge's input, not the model: prompt v2 + drop "alert: none"; 0.879->0.903 on 19 answers; alerts 4->0; production 0.920->0.959; remaining real generator stretching), D43 (one JSON log line per request to CloudWatch).
- PANEL_NOTES.md — the measured-RAG panel line summary.
- evals/online_review.py — the on-demand re-judge job.
- evals/gate.py — context_block(..., for_judge=True) and the shared judge.
- evals/tracking.py — Langfuse trace/score wiring.

External:
- Langfuse Cloud (free tier, US region) — the tracing/scoring backend; CloudWatch Logs.

No external numbers introduced. No "trained model" claim.
