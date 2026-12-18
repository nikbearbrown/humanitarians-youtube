# Stage 2 redo, 2A + 2B — ingestion and PDF processing, rebuilt without Alembic

**Week:** 26–30 Oct 2026 · commit days Oct 26 · 28 · 30
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`707d8a1`](https://github.com/RishabhHM/AI-Research-Assistant/commit/707d8a130c7fd876f4d5868afc0162a0f5a31ab9)

- **Drive:** https://drive.google.com/drive/folders/17U8Ix1dKXu1yql94NNUSO13rnzT_dJ1e
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-7.mp4` (16:9, 4:50) · `short/research-assistant-part-7-short.mp4` (9:16, 1:24)
- **Previous:** [Stage 2C, first pass](../2026-10-23-research-assistant-part-6/)

## Why Stage 2 was redone

The first pass (5–23 Oct) added Alembic in 2A. On review, everything in the database is a **cache of
arXiv**: any table can be dropped and re-ingested in minutes. Migrations added moving parts (a
`migrate` container, a migrations folder, autogenerate review, an image rebuild for every revision)
without protecting any data. **Alembic comes back once the database holds data that is expensive to
recreate**, most likely embeddings in a later stage.

- The first pass is kept, pushed, on the `explore_alembic` branch.
- `main` was reset to the end of Stage 1, the Stage 1 fixes re-applied, and Stage 2 **rebuilt by hand**,
  step by step: the reasoning, then the first-pass commit to compare against, then typed, verified and
  committed. Docker was wiped completely first (containers, volumes, images), so nothing stale could
  hide a mistake.
- What replaces migrations: `create_tables()` (`Base.metadata.create_all`) is called from every entry
  point (API lifespan, ingest script, seed script, DAG task). Schema change recipe:
  `DROP TABLE papers` → `docker compose up -d --build api` → re-ingest.

## What was built (14 commits)

| Step | What it does |
|---|---|
| Stage 1 fixes | `Paper` inherits timestamps from `TimestampMixin`; `.gitignore` no longer ignores `test_*.py`, so the Stage 1 tests and `test_dag.py` are committed |
| arXiv settings | Nested `ArxivSettings`; bounds encode the rules (`rate_limit_delay ≥ 3.0`, `max_results` 1..2000); `.env.example` gains the Postgres variables compose needs |
| Feed parser | Atom feed → `ArxivPaper`; version-less `arxiv_id` (one row per paper); real-feed fixture |
| HTTP client | One shared, injectable `RateLimiter` (3 s); retries with backoff, jitter and `Retry-After`; 4xx not retried; paging guarded against empty pages; **client and rate-limiter tests written with the code** |
| Bulk upsert | One `INSERT … ON CONFLICT (arxiv_id) DO UPDATE` per batch, whitelisted columns, in-batch duplicates removed first; `scripts/ingest_papers.py` |
| Metadata DAG | `arxiv_ingestion` with `ingest_metadata` (manual trigger this week) |
| PDF cache | Atomic, per-version file names, `%PDF-` check, size limit (`skipped`, not `failed`), downloads through the same rate limiter |
| Docling | In Airflow only: `docling==2.144.0` pinned in both places, CPU PyTorch, models baked in at build time, `HF_HUB_OFFLINE=1`; the API image never gets it |
| PDF columns | `pdf_status` enum with a CHECK constraint, attempts, error, timestamps, `parser_version`, deferred `sections` JSONB — applied with the drop-and-rebuild recipe, no migration |
| Parser service + queue | `DoclingParser`; `process_pending_pdfs` with one transaction per paper; a new PDF version resets a paper to `pending`; the PDF task runs after metadata in the DAG |

## Results

| Measure | Value |
|---|---|
| Live arXiv check | cs.AI 219,819 papers in total; Sep 1 = 246 papers over 5 pages |
| Idempotent upsert | re-running the same day kept 247 rows (246 refreshed) |
| DAG test | 150 papers fetched (Sep 2), `success` |
| Docling in Airflow | BERT: 16 pages, 31 sections, fully offline |
| API image | **416 MB** (it was 10.5 GB while an unsaved Dockerfile pulled CUDA torch) |
| PDF queue | new version → `pending/0`; same URL stays `parsed`; 3 papers parsed, then 2 more via the DAG with `pdf_limit=2` |

## Differences from the first pass

| | First pass (`explore_alembic`) | Redo (`main`) |
|---|---|---|
| Schema | Alembic, a `migrate` container | `create_all` everywhere; drop + rebuild + re-ingest |
| Client and cache tests | Deferred | Written with the code |
| Docling version | `>=` locally | `==2.144.0` in both places |
| API image | — | `--no-default-groups`, 416 MB |

## Lessons

1. **Save before running.** Several "bugs" were unsaved files.
2. **`restart` keeps the old container; `up -d` recreates it; `--build` re-copies code.** The API copies `src/`, Airflow mounts it.
3. **Lint after a step is complete,** or `ruff --fix` deletes imports that aren't used yet.
4. **Fakes must copy real responses,** headers included.
5. **No inline `#` comments in commands pasted into zsh.**
