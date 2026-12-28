# Stage 3A — indexing: Postgres stays the truth, OpenSearch becomes a rebuildable copy

**Week:** 9–13 Nov 2026 · commit days Nov 9 · 11 · 13
**Project:** AI Research Assistant — production RAG over arXiv papers
**Repository:** https://github.com/RishabhHM/AI-Research-Assistant
**Evidence of commit:** [`70ba895`](https://github.com/RishabhHM/AI-Research-Assistant/commit/70ba8959134c568e32c059a60b82ca699ad62020)

- **Drive:** https://drive.google.com/drive/folders/1iL-FzEHufKBDzbFrftWNIgIHItVxWGQr
- **Frictional log:** [FRICTIONAL.md](FRICTIONAL.md)
- **Video:** `research-assistant-part-9.mp4` (16:9, 4:47) · `short/research-assistant-part-9-short.mp4` (9:16, 0:57)
- **Previous:** [Stage 2C redo](../2026-11-06-research-assistant-stage-2c-redo/)

## What this stage was for

Stage 3 makes the papers in Postgres searchable with BM25. 3A copies them into OpenSearch, every day,
through a DAG task and a no-downtime rebuild script. Principles: **Postgres is the source of truth and
OpenSearch a copy that can be rebuilt**; **a mapping is a schema** that can't change in place, so a change
means a new index version behind an alias.

Starting point: OpenSearch 2.19 healthy but with no index; 803 papers in Postgres, 7 parsed.

## What was built (7 commits)

| Step | What it does |
|---|---|
| Settings | Nested `OpenSearchSettings` (`OPENSEARCH__HOST`, alias, timeout); `routers/ping.py` → `health.py` (the `/ping` URL unchanged — URLs are a contract, file names aren't) |
| Mapping + alias | Analyzers chosen with `_analyze` on real text: `english` for title and abstract, `standard` for authors (stemming turns Williams → william, Mary → mari). `"dynamic": "strict"`; versioned index `arxiv-papers-v1` created together with its alias `arxiv-papers` |
| `indexed_at` queue | A paper needs indexing when `indexed_at IS NULL OR indexed_at < updated_at`; marked with **the version that was read** (optimistic), so a paper changed mid-run stays queued |
| Bulk indexer | `helpers.bulk`, one refresh at the end, `_id = arxiv_id`; a bad document is recorded and the rest go in; connection errors still raise |
| DAG branch | `index_papers` runs right after ingestion, `all_done`, independent of PDF processing; the report shows papers still waiting |
| Blue-green rebuild | `scripts/reindex.py`: new index → copy every paper (keyset paging) → **count check** → atomic alias swap → catch up → delete old. Any failure before the swap deletes the new index and leaves the alias alone |

```
ingest_metadata ─┬─> index_papers ───────────────────┐
                 └─> process_pdfs ──> prune_pdf_cache ┴─> report
```

## Results

| Measure | Value |
|---|---|
| Strict mapping | an unknown field (`titel`) → `strict_dynamic_mapping_exception` |
| First indexing run | 803 papers indexed; next run 0 |
| Change detection | a title edited in SQL → queued → re-indexed, `_count` still 803 (overwritten, not duplicated); end-to-end through the DAG too |
| Rebuild | `copied=803`, alias moved, old index deleted; `--keep-old` shows both side by side |
| Checks | 48 tests; mypy clean on 40 files; `check-dags` clean |

## Not copied from the course reference, and why

| Reference | Here | Why |
|---|---|---|
| One `index()` call per paper with `refresh=True` | `helpers.bulk`, one refresh at the end | A refresh per document is the classic bulk anti-pattern |
| Indexes only the papers fetched in this run | `indexed_at` queue | A failed run leaves gaps the reference never fills |
| Indexing after PDF processing | A branch right after ingestion | PDF failures shouldn't stop search updating |
| A fixed index name; `force=True` deletes and recreates it | Versioned index behind an alias, blue-green rebuild | Recreating in place means downtime, and an empty index if it fails |

## Deferred

`upsert_many` bumps `updated_at` even when nothing changed (~1,000 needless re-indexes a day) · no
database index for the queue (fine at thousands of rows) · a write alias during rebuilds.
