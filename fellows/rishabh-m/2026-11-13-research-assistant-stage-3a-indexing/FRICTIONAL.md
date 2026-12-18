# Frictional log — AI Research Assistant, Stage 3A (indexing)

## 2026-11-13 — papers copied into OpenSearch, and a rebuild that checks before it goes live

- **Drive:** https://drive.google.com/drive/folders/1iL-FzEHufKBDzbFrftWNIgIHItVxWGQr
- **Evidence of commit:** [`70ba895`](https://github.com/RishabhHM/AI-Research-Assistant/commit/70ba8959134c568e32c059a60b82ca699ad62020)

**What I was working on.** Copying papers from Postgres into a versioned OpenSearch index: settings, an
explicit mapping behind an alias, an `indexed_at` queue, a bulk indexer, a DAG branch, and a rebuild
script that swaps the alias with no downtime.

**What I tried, and what I expected.**
- I expected renaming an environment variable to be a one-file change.
- I expected `DROP TABLE` + rebuild to give me the new `indexed_at` column.
- I expected a naive `indexed_at = now()` to be wrong because timestamps drift.
- I expected the rebuild to be safe because the alias swap is atomic.

**Where it resisted, and what I did next.**
- **`/health` said OpenSearch was unreachable at `localhost:9200`.** `compose.yaml` wasn't saved, so the
  containers still set the old `OPENSEARCH_HOST`, which settings now ignore, and `.env`'s `localhost`
  value won. I saved compose with the new name and recreated the containers.
- **The `DROP TABLE` silently didn't happen.** I used the placeholder user from `.env.example`, psql
  failed, `create_all` saw the old table and left it alone, and the first query failed on the missing
  column. I now let psql read the names from the container's own environment, and check `\d papers`
  before re-ingesting.
- **My `now()` assumption was wrong.** In Postgres `now()` is the transaction start time; the real reason
  for marking the version that was read is the race. SQLite couldn't stand in for this: it compares
  timestamps as strings. I tested the pattern on a TEMPORARY table in Postgres.
- **The rebuild swapped the alias to an EMPTY index.** `bulk_index` gained an `index` parameter but still
  wrote through the alias, and the rebuild counted papers *sent*, not papers *in the new index*. mypy
  accepted the unused parameter and the unit test mocked `search`. I fixed both typos and added a count
  check before the swap, with a test that captures exactly this bug.
- **That new test then hung.** The fixes weren't saved; a `MagicMock` repository is always truthy, so
  neither loop exit fired. I stopped it and turned on auto-save.

**What Claude contributed, and what I did with it.**
<!-- TODO(Rishabh): confirm this section; the Stage 3 doc credits Claude explicitly only for 3B. -->
- **Plan:** the stage plan and its proposed decisions, which I reviewed and confirmed before Step 1.
- **Review:** caught two things I had missed in the DAG step — the tags change and `unindexed` in the
  report's return value.
- Accepted:
  - **Indexing as a branch right after ingestion, `all_done`,** instead of after PDF processing.
  - **No PDF body in the index yet:** only 7 of 803 papers are parsed, so body text would favour them.
    Body text comes back as chunks in Stage 4.
- Rejected (from the course reference):
  - **One `index()` call per paper with `refresh=True`**, and **recreating a fixed index in place.**

**What I understand now, and what I still do not.**
- Understood:
  - **Verify what landed, not what was sent,** before anything goes live. An atomic swap is only as safe
    as the check in front of it.
  - A renamed variable has to change everywhere it is set; `extra="ignore"` turns a missed one into a
    silent fallback.
  - `create_all` never alters a table, so a failed drop looks like success.
- Not understood / not verified:
  - The upsert re-indexes the whole five-day window every day even when nothing changed.
  - Behaviour of the rebuild when the DAG writes during the copy is covered by the catch-up step, but
    hasn't been tested under real concurrency.
