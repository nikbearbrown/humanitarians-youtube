# FACTCHECK — research-assistant-part-13

Status: checked 2026-12-17 by Claude against the Stage 5 doc (`Stage 5 - Question Answering.md`: Decisions, Part 5A Steps 1–4 and the cold-load fix) and the code at commits 7d0d56b..6ccae24 (Dec 7–8); signed off by Rishabh.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B02 | Code word at the start of an 8,452-token prompt; default context read 4,096, cut silently, answered "cloudy"; num_ctx 16,384 read all, "PELICAN"; num_ctx always set; worked out with Claude, written by Rishabh | PASS | Step 1 "The context-window trap"; Claude's role as Rishabh stated it | — |
| 2 | B03 | 1B unreliable (once only citation numbers; refused answerable questions); qwen named papers instead of [n]; llama3.2:3b correct, cited, exact refusal for banana bread | PASS | Step 1 benchmark table | — |
| 3 | B04 | CPU (Docker on a Mac, no GPU): 3B answers 50–100 s; native Ollama on the Mac, containers via the host; same benchmark 1–3 s, ~50× faster | PASS | Step 1 benchmark + "Native Ollama"; Decisions | CPU figures quoted as the doc's range only |
| 4 | B05 | llama3.2:3b; 5 passages (+1 s over 3); num_ctx 8,192 always; num_predict 300; temp 0.1; timeout 60 s; native default 2,048 | PASS | Step 1 Decisions; "The context trap got worse" | — |
| 5 | B06 | Cut-prompt flag when tokens read ≥ num_ctx − num_predict; errors unreachable / timeout / rejected, separate | PASS | Step 2 Decisions 3–4; client.py @c2519eb `_result`, verbatim, comment wrapped, … = omitted | Labelled |
| 6 | B07 | Stream closed after 5 pieces; Ollama log: cancelled at n_tokens = 48 | PASS | Step 2 Verify (early stop) | — |
| 7 | B08 | Embedding cold load 9.7 s > 10 s query timeout; Ollama abandons a load when the client disconnects; every retry fails; fix keep_alive (24 h) + 30 s; cold search 200 in 7.7 s, then 0.3 s | PASS | "Fix: The Embedding Model's Cold Load" | — |
| 8 | B09 | 42 real chunks: median 5.5 chars/token, densest 3.3; budget assumes 3; ≈ 7,700-token budget | PASS | Step 3 "Measured first"; Decision 2 | — |
| 9 | B10 | Rules inline cited 1 in 3; system prompt 2 of 2 (single-paper); an example with content was copied into an unrelated answer; refer by number, never title | PASS | Step 3 "Measured first" table | — |
| 10 | B11 | Exact refusal sentence; cite every factual sentence by number; never by title; nothing from outside; only cited papers returned | PASS | prompt.py @c039af3 `REFUSAL` / `SYSTEM_PROMPT`, verbatim, string pieces re-wrapped | Labelled |
| 11 | B12 | /ask: same hybrid search, top 5 passages, prompt, generate, citations read back, only cited papers; Stage 1 contract kept, fields added | PASS | Step 4 Flow + Decisions 1, 3 | — |
| 12 | B13 | Live: RAG [1] 4.89 s; MoE [2] 4.61 s; hallucination all five 7.10 s; banana bread refused 1.26 s, no sources | PASS | Step 4 Verify table | Rounded to 0.1 s |
| 13 | B14 | Ollama stopped → 503 in 0.04 s; model not pulled → 502 with Ollama's message; timeout → 504; cut prompt → 500 (our bug); uncited answers flagged | PASS | Step 4 Decisions 4–6 + Verify | — |
| 14 | B15 | Hosted model may fit without a usable GPU or for large-model reasoning | EXEMPT | Editorial judgment | — |
| 15 | B16 | Verdict lines restate B02–B14 | PASS | as rows above | — |

Omitted by design: the doc's note on other load during the CPU run, Stage 5B, the course reference.
