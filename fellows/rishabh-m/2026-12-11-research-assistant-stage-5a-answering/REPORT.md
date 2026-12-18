# Stage 5A — generation and `/ask`: answers from the papers, cited or refused

**Week:** 7–11 Dec 2026 · commit days Dec 7 · Dec 8
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`6ccae24`](https://github.com/RishabhHM/AI-Research-Assistant/commit/6ccae245b970d7d13fe2f55cfa870cb1bf79529b)

- **Drive:** https://drive.google.com/drive/folders/1_8jSMEF5M7gy1OiSOKuRQtgCFNd4sh3B
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-13.mp4` (16:9, 5:24) · `short/research-assistant-part-13-short.mp4` (9:16, 1:02) — *backfilled video*
- **Previous:** [Stage 4B](../2026-12-04-research-assistant-stage-4b-hybrid/)

## What this stage was for

`POST /ask` answers a question from the papers themselves: Stage 4's hybrid search retrieves passages, a
local LLM writes an answer citing them as `[1]`, `[2]`…, and only the cited papers come back as sources.
When the passages don't cover a question, it says so instead of inventing an answer. Guiding rule:
**grounded or silent**. 5A builds generation and the real `/ask`; streaming, quality and a UI follow in 5B.

## What was built (5 commits; Step 1 is measurement only)

| Step | What it does |
|---|---|
| 1 · Measure the LLMs | The context-window trap confirmed; three candidates on real RAG prompts; `llama3.2:3b` chosen for quality; CPU too slow, so Ollama moved natively onto the Mac's GPU (containers reach it on the host) — `7d0d56b` |
| 2 · Generation client | `GENERATION__` settings (`num_ctx` 8,192 always sent, `num_predict` 300, temperature 0.1, 60 s timeout, `keep_alive` 30m); whole and streamed; unreachable / timeout / rejected as separate errors; a cut-prompt safety net; a stream that stops at the server when the client leaves |
| Fix · Cold load | The embedding model's first load (9.7 s) outlasted the 10 s query timeout, and Ollama abandons a load when its client disconnects: `keep_alive` 24h and a 30 s query timeout |
| 3 · Prompt and citations | Token budget from real counts (chars ÷ 3); rules in Ollama's system prompt; a fixed refusal sentence; citations read back by a pure function; only cited passages become sources |
| 4 · The real `/ask` | Same hybrid search as `/search`, top 5 passages, prompt, generation, citations; Stage 1's contract extended, not changed; uncited answers returned but flagged; 503 / 502 / 504 / 500 for down / rejected / slow / our bug |

## Measurements that set the design

| What | Finding |
|---|---|
| Context trap | 8,452-token prompt, code word at the start: Ollama's default read 4,096 tokens and answered wrong; `num_ctx` 16,384 read all of it |
| Models on real prompts | 1B fast but unreliable; qwen2.5:3b named papers instead of citing; **llama3.2:3b** correct, cited, refused exactly |
| Where it runs | CPU in Docker: 50–100 s per 3B answer; native Metal GPU: 1–3 s, ~50× faster |
| Tokens | median 5.5 chars/token, densest 3.3 → budget at 3 |
| Prompt variants | rules inline cited 1 in 3 sentences; system prompt 2 of 2; an example with content was copied into an unrelated answer |

## Results (live, `POST /api/v1/ask`)

| Question | Result | Total time |
|---|---|---|
| RAG with unreliable documents | answered, [1] | 4.89 s |
| MoE expert skipping | answered, [2] | 4.61 s |
| Hallucination detection | answered, all five cited | 7.10 s |
| Banana bread | refused, no sources | 1.26 s |

Ollama stopped → 503 in 0.04 s; a model that isn't pulled → 502 with Ollama's message. 131 tests.
