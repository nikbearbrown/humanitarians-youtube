# Ameya D.

**Role:** Quantitative Research Contributor  
**Project:** Brutalist, Humanitarians AI explainer films (RAG / Mycroft / Donor-Assistant series)  
**Project Manager:** Sanjana Rao  
**GitHub:** [@Ameya-Deshmukh26](https://github.com/Ameya-Deshmukh26)

Weekly video reports and STEM explainers. Built with the
[brutalist.art](https://github.com/nikbearbrown/brutalist.art) toolkit
(audio-first, local, free).

## Voice
Kokoro **Onyx** (`am_onyx`), persona **"Liam, in for Ameya."** One voice, kept
across the series. Channel: **@HumanitariansAI**.

## The RAG series
A plain-spoken walk through how retrieval-augmented generation actually works,
grounded end to end in one real project (`Ameya-Deshmukh26/fin-disclosure-rag`):
First Principles → Answers That Matter (evaluation) → Reranking → Vector Search
(HNSW/IVF) → LLM Inference → Quantization → Caching → Chunking → Tokenization →
Embeddings & Batching. Plus finance/STEM and weekly Mycroft work videos.

## Episodes

| Date | Folder | Kind | Deliverable |
|---|---|---|---|
| 2026-08-03 | `2026-08-03-congress-cluster-signal-mycroft/` | Work | `Mycroft_AmeyaDeshmukh_2026-08-03.mp4` |
| 2026-08-07 | `2026-08-07-margin-and-short-selling/` | STEM (finance) | `MarginAndShortSelling_AmeyaDeshmukh_2026-08-07.mp4` |
| 2026-08-14 | `2026-08-14-rag-pipeline-pytorch/` | STEM | `RAGPipelinePyTorch_AmeyaDeshmukh_2026-08-14.mp4` |
| 2026-08-21 | `2026-08-21-rag-from-first-principles/` | STEM (RAG) | `RAGFirstPrinciples_AmeyaDeshmukh_2026-08-21.mp4` |
| 2026-08-25 | `2026-08-25-rag-answers-that-matter/` | STEM (RAG) | `RAGAnswersThatMatter_AmeyaDeshmukh_2026-08-25.mp4` |
| 2026-08-31 | `2026-08-31-the-rag-system-i-built-mycroft/` | Work | `Mycroft_AmeyaDeshmukh_2026-08-31.mp4` |
| 2026-08-31 | `2026-08-31-rag-reranking/` | STEM (RAG) | `RAGReranking_AmeyaDeshmukh_2026-08-31.mp4` |
| 2026-09-04 | `2026-09-04-rag-vector-search/` | STEM (RAG) | `RAGVectorSearch_AmeyaDeshmukh_2026-09-04.mp4` |
| 2026-09-11 | `2026-09-11-llm-inference/` | STEM (RAG) | `LLMInference_AmeyaDeshmukh_2026-09-11.mp4` |
| 2026-09-18 | `2026-09-18-rag-quantization/` | STEM (RAG) | `RAGQuantization_AmeyaDeshmukh_2026-09-18.mp4` |
| 2026-09-25 | `2026-09-25-rag-caching/` | STEM (RAG) | `RAGCaching_AmeyaDeshmukh_2026-09-25.mp4` |
| 2026-10-02 | `2026-10-02-rag-chunking/` | STEM (RAG) | `RAGChunking_AmeyaDeshmukh_2026-10-02.mp4` |
| 2026-10-09 | `2026-10-09-rag-tokenization/` | STEM (RAG) | `RAGTokenization_AmeyaDeshmukh_2026-10-09.mp4` |
| 2026-10-16 | `2026-10-16-rag-embeddings/` | STEM (RAG) | `RAGEmbeddings_AmeyaDeshmukh_2026-10-16.mp4` |
| 2026-10-23 | `2026-10-23-rag-eval-production/` | STEM (RAG) | `RAGEvalProduction_AmeyaDeshmukh_2026-10-23.mp4` |

Each folder holds the **beat sheet + source + a QC snapshot** (`qc-sheet.png`),
and every reel also has a **9:16 Short** under `vertical/`. Audio/video files are
not committed here, they render locally from the beat sheet, and the masters go
to the Humanitarians AI Drive / YouTube. Full source (with the real project code
shown on screen) lives at `Ameya-Deshmukh26/fin-disclosure-rag` and
`Ameya-Deshmukh26/MCP-Stocks_indication` under `youtube/`.

## Donor-Assistant: Measured RAG season (new)

A 12-episode season, one episode per stage of a production RAG system (ingestion →
observability), each delivered as a 4K 16:9 explainer plus a 9:16 Short (24 videos).
Every on-screen figure is grounded in the `donor-assistant` project's decision log
(`DECISIONS.md`, `reports/`, `PANEL_NOTES.md`), served/final numbers only, no
trained-model claims; each episode carries its own FACTCHECK. Source lives at
`Ameya-Deshmukh26/donor-assistant` under `youtube/<slug>/`; plan at
`donor-assistant/youtube/SEASON_PLAN.md`; masters on the Humanitarians AI Drive
(`new series/new_series_long` + `new_series_short`). From this series on, narration
uses my own name, "Ameya Deshmukh," in place of the earlier "Liam, in for Ameya"
persona. Weekly progress reports and decks are under dated
`YYYY-MM-DD-weekly-presentation/` folders (see `2026-12-03-weekly-presentation/`).

The underlying system is an in-house, fully-measured rebuild of Charity Navigator's
donor search. Source for each episode (beat sheet, scene code, FACTCHECK, QC sheet,
and the 9:16 Short under `vertical/`) is committed here; video masters are not.

| Date | Folder | Stage | Deliverable |
|---|---|---|---|
| 2026-10-30 | `2026-10-30-one-source-of-truth/` | Ingestion | `OneSourceOfTruth_AmeyaDeshmukh_2026-10-30.mp4` |
| 2026-11-06 | `2026-11-06-the-url-rule/` | Cleaning | `TheRuleThatDropped84Percent_AmeyaDeshmukh_2026-11-06.mp4` |
| 2026-11-13 | `2026-11-13-512-vs-1024/` | Embedding | `512vs1024_AmeyaDeshmukh_2026-11-13.mp4` |
| 2026-11-20 | `2026-11-20-it-flipped/` | Parsing + rewrite | `ItFlipped_AmeyaDeshmukh_2026-11-20.mp4` |
| 2026-11-27 | `2026-11-27-why-not-the-vector-index/` | Retrieval | `WhyNotTheVectorIndex_AmeyaDeshmukh_2026-11-27.mp4` |
| 2026-12-04 | `2026-12-04-plus-point-046/` | Reranking | `PlusPoint046ForPlus2s_AmeyaDeshmukh_2026-12-04.mp4` |
| 2026-12-11 | `2026-12-11-cheaper-and-safer/` | Generation | `CheaperAndSafer_AmeyaDeshmukh_2026-12-11.mp4` |
| 2026-12-18 | `2026-12-18-the-number-lock/` | Guardrails | `TheNumberLock_AmeyaDeshmukh_2026-12-18.mp4` |
| 2026-12-25 | `2026-12-25-no-human-labels/` | Eval methodology | `NoHumanLabels_AmeyaDeshmukh_2026-12-25.mp4` |
| 2027-01-01 | `2027-01-01-the-gate/` | Eval gate / CI | `TheGateThatCaughtMyBug_AmeyaDeshmukh_2027-01-01.mp4` |
| 2027-01-08 | `2027-01-08-zero-at-rest/` | Deployment | `ZeroAtRest_AmeyaDeshmukh_2027-01-08.mp4` |
| 2027-01-15 | `2027-01-15-when-the-judge-hallucinated/` | Observability | `WhenTheJudgeHallucinated_AmeyaDeshmukh_2027-01-15.mp4` |

Dates are the staggered weekly release schedule; all 12 are rendered and QC-clean now.

## Frictional log

Every work subfolder here carries its own `FRICTIONAL.md`, a dated record of the process
behind that specific piece of work, kept beside the evidence it describes: what was tried
and expected, where it resisted and what was done next, what Claude or another person
contributed and what was accepted, changed or rejected, and what is now understood or
still open. Append as you go; never rewrite an earlier entry. It is not graded and not a
performance review. See <https://www.humanitarians.ai/fellows> for what an entry contains.
