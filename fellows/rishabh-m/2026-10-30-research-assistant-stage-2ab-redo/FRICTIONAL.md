# Frictional log — AI Research Assistant, Stage 2 redo (2A + 2B)

## 2026-10-30 — Stage 2 rebuilt by hand, without Alembic

- **Drive:** https://drive.google.com/drive/folders/17U8Ix1dKXu1yql94NNUSO13rnzT_dJ1e
- **Evidence of commit:** [`707d8a1`](https://github.com/RishabhHM/AI-Research-Assistant/commit/707d8a130c7fd876f4d5868afc0162a0f5a31ab9)

**What I was working on.** Rebuilding Stage 2's metadata ingestion and PDF processing from the end of
Stage 1, this time without Alembic. The first pass stays on `explore_alembic`; `main` was reset and every
step typed again by hand.

**What I tried, and what I expected.**
- I expected Alembic to be worth its cost from the start. Looking again, every table is a cache of arXiv
  that re-ingests in minutes, so migrations protected no data.
- I expected the reset `main` to carry all of Stage 1. It didn't: two fixes from 5 Oct lived only in the
  first pass.
- I expected restarting a container to pick up my changes.
- I expected a fake HTTP response to be good enough if its body was right.

**Where it resisted, and what I did next.**
- **Two Stage 1 fixes disappeared with the reset:** `Paper` overrode the mixin's timestamps, and
  `.gitignore` ignored `test_*.py`, so the Stage 1 tests and `test_dag.py` had never been committed. I
  re-applied both before anything else.
- **The 400-error test failed** once the client started checking the Content-Type. A `curl` showed arXiv
  sends `application/atom+xml` for errors, so the fake response got that header.
- **Docling resolved to 2.159.0 locally** with `>=`. I pinned `==2.144.0` in both places, with a comment
  to keep them in step.
- **The API image grew to 10.5 GB** (CUDA torch) because my Dockerfile edit wasn't saved. Saved: 416 MB,
  and `import docling` fails there as intended.
- **After `DROP TABLE`, a restart brought back the old schema:** the API image has `src/` baked in. I
  dropped again and rebuilt with `--build`.
- **`ruff check --fix` deleted imports I hadn't used yet,** because I linted mid-step.
- **`HF_HUB_OFFLINE` error:** `restart` kept the old environment; `up -d` recreated the container.
- **zsh read `# …` comments in pasted commands as arguments.**

**What Claude contributed, and what I did with it.**
- **Brainstorming:** I worked out the reasoning for each step, including dropping Alembic, by
  brainstorming it with Claude. The final call was mine.
- **Code:** for each step I wrote a rough version myself, comparing against the first-pass commit. Claude
  then helped with error handling, following what we had agreed in the brainstorm.
- **Tests:** Claude helped write the client, rate-limiter and cache tests, this time with the code rather
  than deferred.
- **Logic checks:** before each commit, Claude checked the logic against lint, tests and the live run.
- Accepted:
  - **Dropping Alembic for now**, with a stated condition for bringing it back (data that is expensive
    to recreate).
  - **Tests written with the code** instead of deferred, as in the first pass.
  - **Docling pinned to one exact version** in both places, after the local copy drifted.
- Rejected:
  - **Cherry-picking the first-pass commits.** Only two of them really depended on Alembic, but typing
    each step again was the point of the redo.

**What I understand now, and what I still do not.**
- Understood:
  - **`restart` ≠ `up -d` ≠ `--build`**, and which of my containers copy code and which mount it.
  - `create_all` only creates missing tables; it never alters an existing one.
  - A fake must copy the real response, headers included.
- Not understood / not verified:
  - The upsert and the PDF queue have no tests against real Postgres; the SQL is checked by hand.
  - `create_all` could race between the API and the DAG on an empty database.
  - A system-wide failure would use up every paper's attempts; nothing stops the batch early.
