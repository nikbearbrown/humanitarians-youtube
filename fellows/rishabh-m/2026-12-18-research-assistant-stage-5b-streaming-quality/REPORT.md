# Stage 5B — streaming, answer quality and a page to ask from

**Week:** 14–18 Dec 2026 · commit days Dec 15 · Dec 16
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`f5e2404`](https://github.com/RishabhHM/AI-Research-Assistant/commit/f5e240449c2716897751258f74aae286b24d62d5)

- **Drive:** https://drive.google.com/drive/folders/1YkZ9RJ2-kHveAEp8WodoepIv8P62i9Xf
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-14.mp4` (16:9, 5:58) · `short/research-assistant-part-14-short.mp4` (9:16, 0:59) — *backfilled video*
- **Previous:** [Stage 5A](../2026-12-11-research-assistant-stage-5a-answering/)

## What this stage was for

5A gave `/ask`: answers written by a local LLM from the papers, cited as `[1]`, `[2]`… or refused. 5B
makes it usable and measured: decide whether off-topic questions need a score cut-off, stream the answer
as it is written, test both endpoints, judge answer quality against a bar set before scoring, and put a
page in front of it. Guiding rule, still: **grounded or silent**.

## What was built (6 commits)

| Step | What it does |
|---|---|
| 5 · A threshold? | Best-chunk scores measured for 24 questions in three groups; no threshold (the data rejected it); the 24 questions saved for Step 8 — `4a7cfb1` |
| 6 · `POST /ask/stream` | Server-sent events: `passages` right after retrieval, `token`s as written, then `done` = exactly `/ask`'s response; failures before the stream are plain 503s, after it starts `error` events; a disconnect stops Ollama — `98168fb` |
| 7 · Tests | The real service over a fake search and a fake model: refusals, uncited answers, BM25 fallback, every error code, event order, errors mid-stream; three tests seen failing on purpose — `6862ba7` |
| 8 · Answer quality | 24 questions through the real system, 5 passages vs 3, every cited sentence judged against its passage; pass bar set before scoring — `b985b8d` |
| 9 · Minimal page | One static HTML file served at `/`: streams the answer, links each `[n]` to its passage, a Stop button that stops the model; untrusted text never inserted as HTML — `9acc8ae` |
| 10 · README | Stage 5 section, Quick Start for `/ask` and the page — `f5e2404` |

## Measurements that set the design

| What | Finding |
|---|---|
| Best-chunk scores | off-topic 0.766–0.811 · AI but not covered 0.803–0.865 · on-topic 0.864–0.920 |
| Threshold | rejected: uncovered AI questions overlap on-topic (AlphaFold 0.865 > lowest on-topic 0.864); the prompt's refusal and the `uncited` flag already cover them |
| First token | 3.55 s (0.7 s retrieval + ~2.8 s reading the prompt), full answer 5.8 s |
| Disconnect | after 137 tokens, Ollama's log shows the task cancelled, well before the 300-token cap |

## Results (Step 8, 24 questions)

| Measure | 5 passages | 3 passages | Bar |
|---|---|---|---|
| Answerable, answered | **10/11** ✅ | 9/11 ❌ | ≤ 1 miss |
| Unanswerable, no sources | **12/13** ✅ | 12/13 ✅ | ≤ 1 miss |
| Right paper cited | **9/11** ✅ | 7/11 ❌ | ≤ 2 misses |
| Citation support | **21/24 = 88%** ❌ | 16/17 = 94% ✅ | ≥ 90% |
| Citation coverage | **23/26 = 88%** ✅ | 17/24 = 71% ✅ | ≥ 70% |
| Time (median / max) | **4.5 / 8.0 s** ✅ | 3.1 / 6.2 s | ≤ 8 / ≤ 15 s |

5 passages stay. Citation support misses the bar by one citation; accepted and documented, since the page
shows every cited passage. Next stage first: measure a larger model with the same harness. 151 tests.
