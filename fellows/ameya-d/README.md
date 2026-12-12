# Ameya Deshmukh, Humanitarians AI Fellow

**Agreement end date (per Fellows roster):** February 1, 2027

**Role:** Quantitative Research Contributor / AI Engineer
**Project:** Charity Navigator Donor Assistant (Measured RAG), plus the explainer-film series that teaches it
**Project Manager:** Sanjana Rao
**GitHub:** [@Ameya-Deshmukh26](https://github.com/Ameya-Deshmukh26)

---

## Flagship: Charity Navigator Donor Assistant

An in-house, fully-measured rebuild of Charity Navigator's donor search. A donor asks a
plain question ("food banks in Ohio with 4 stars") and gets a cited JSON answer where every
number is checked against a source field. The guiding rule: **every answer is cited, every
number is checked, and every stage was chosen by an offline A/B test.** Built as the
engineering artifact for the Charity Navigator AI-engineering panel.

### What we did

- **Data (one source of truth).** Pulled the whole Hunger + Housing charity slice from the
  Charity Navigator Data API (20,253 orgs) in 11 requests, keyed by EIN, provenance per field.
  Money questions are refused by design (the plan has no dollar figures), rather than guessed.
- **Cleaning.** Validated and typed every row, split into a facts table (all orgs) and a
  search index (19,466 with a usable mission), 0 quarantined. Caught a naive URL rule that
  dropped 84% of real websites; the fixed rule keeps 98%.
- **Embedding + retrieval.** Chose Amazon Titan V2 at 512 dims (ties 1024 at a third the
  index size: 47 MB vs 141 MB). Served retrieval is exact, filter-first cosine in Postgres,
  **nDCG@5 0.721**, p50 54 ms. Showed HNSW returned under 20 results on 33 of 104 queries, so
  the exact path ships and the index stays as the scaling path.
- **Query parsing + rewrite.** An Amazon Nova Micro parser turns the question into filters at
  95.2% exact match. The rewrite first measured as a loss; a pooling-bias re-judge flipped it
  to a win (+0.029 to +0.065 nDCG@5). A documented "measurement honesty" story.
- **Generation + guardrails.** Served model gpt-oss-120b: **groundedness 0.919**, number
  lock 99.3%, citations valid 100%, injection resisted 9/10, at **$0.23 per 1,000 answers**
  (beats the pricier arm on cost and safety). The number lock caught both candidate models
  "fixing" a source typo "1218" into "12 to 18".
- **Evaluation.** No human labels; graded golden sets validated by tri-family model agreement
  (quadratic kappa 0.70 to 0.80). A regression gate runs the real served path and blocks a
  deploy on any drop; it caught a schema bug at groundedness 0.0 before it shipped.
- **Deployment + observability.** Neon Postgres + pgvector and an AWS Lambda container, both
  scale to zero: 89 MB of the 512 MB free tier, cold start 18.9 s, warm answer 1.9 s,
  **$0 at rest**. Langfuse traces every request; a judge-hallucination fix (prompt, not model
  swap) raised production groundedness 0.920 to 0.959.

### Evidence

- System source and decision log: `Ameya-Deshmukh26/donor-assistant` (`DECISIONS.md` D0 to D47,
  `reports/`, `PANEL_NOTES.md`, `ARCHITECTURE.md`).
- Explainer-season source: committed here under the dated folders listed below, each with a
  beat sheet, scene code, FACTCHECK (every claim mapped to a source file), and a 9:16 Short.
- Season plan: `donor-assistant/youtube/SEASON_PLAN.md`. Video masters go to the Humanitarians
  AI Drive (`new series/new_series_long` + `new_series_short`); they are not committed here.

### The "Measured RAG" explainer season (12 episodes)

One episode per stage of the system above, each a 4K 16:9 explainer plus a 9:16 Short
(24 videos), narrated in my own name, @HumanitariansAI. All 12 are rendered and passed the
visual QC gate with zero blockers. Dates are the staggered weekly release schedule.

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

Weekly progress reports and decks are under dated `YYYY-MM-DD-weekly-presentation/` folders
(see `2026-12-03-weekly-presentation/`).

---

## The RAG series (earlier work)

A plain-spoken walk through how retrieval-augmented generation actually works, grounded end to
end in one real project (`Ameya-Deshmukh26/fin-disclosure-rag`): First Principles, Answers That
Matter (evaluation), Reranking, Vector Search (HNSW/IVF), LLM Inference, Quantization, Caching,
Chunking, Tokenization, Embeddings. Plus finance/STEM and weekly Mycroft work videos. Full
source (with the real project code on screen) is at `Ameya-Deshmukh26/fin-disclosure-rag` and
`Ameya-Deshmukh26/MCP-Stocks_indication` under `youtube/`.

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

Each folder holds the beat sheet, source, and a QC snapshot (`qc-sheet.png`), and every reel
also has a 9:16 Short under `vertical/`. Audio/video files are not committed here; they render
locally from the beat sheet and the masters go to the Humanitarians AI Drive / YouTube.

## Voice

Kokoro **Onyx** (`am_onyx`), channel **@HumanitariansAI**. The Charity Navigator season and all
work from it forward are narrated in my own name, "Ameya Deshmukh." Earlier reels used the
"Liam, in for Ameya" stand-in persona.

## Frictional log

Every work subfolder carries its own `FRICTIONAL.md`, a dated record of the process behind that
piece of work: what was tried and expected, where it resisted and what was done next, what
Claude or another person contributed and what was accepted, changed, or rejected, and what is
understood or still open. Append as you go; never rewrite an earlier entry. See
<https://www.humanitarians.ai/fellows> for what an entry contains.
