# A Cache Needs No Migrations — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 4:50 (290.2s) · 9:16 Short: 1:24 (84.1s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:15)
> Ciao — this is Rishabh for Humanitarians AI. Part seven. Stage two already worked. This week I threw it away and built it again by hand, without the migration tool. Here's why, and what the second pass caught that the first one missed.

### B01 · OPEN (0:15–0:28)
> Here's the whole video. Migrations protect data worth keeping. My database is only a copy of arXiv, so I rebuilt stage two without them, and the second pass caught bugs the first had hidden.

### B02 · I — Why Redo (0:28–0:41)
> Start with what's in the database. Every row came from arXiv, and arXiv still has it. Drop any table, run the ingest again, and minutes later it's back. So what were my migrations protecting? Nothing yet.

### B03 · I — Why Redo (0:41–1:01)
> And migrations aren't free. Alembic needed its own container, a migrations folder, a review of every generated revision, and an image rebuild for each one. All of that, to protect data I can fetch again. So I wrote down when it comes back: when the database holds something expensive to recreate.

### B04 · I — Why Redo (1:01–1:19)
> Here's what replaced them. Before touching the database, every entry point calls create tables: the API, both scripts, and the DAG. It creates whatever is missing and changes nothing else. A schema change is three steps: drop the table, rebuild the API, re-ingest.

### B05 · II — Built Twice (1:19–1:36)
> The first pass stays on its own branch. Main went back to the end of stage one, and I wiped Docker, so nothing stale could hide a mistake. Then every step again: I talked the reasoning through with Claude, wrote a rough version myself, compared it with the first pass, verified it, and committed.

### B06 · II — Built Twice (1:36–1:53)
> The reset found something on day one. Two stage one fixes lived only in the first pass. The paper model overrode its timestamps, with no defaults. And git ignored every test file, so my stage one tests had never been committed. Both went back in before anything else.

### B07 · III — Ingestion, Again (1:53–2:09)
> Then ingestion, over two days. Settings that refuse a rate limit under three seconds. A parser that keeps one row per paper. One rate limiter every request goes through, with retries. And this time the client tests came with the code, instead of later.

### B08 · III — Ingestion, Again (2:09–2:28)
> Writing the error tests caught a lazy fake. A curl showed arXiv sends its errors with an XML header, and the client only reads the message when it sees one. My fake four hundred had no header, so the test failed, until it got one too. A fake has to copy the real response, headers included.

### B09 · III — Ingestion, Again (2:28–2:47)
> Saving is one statement per batch. And when a paper's PDF link changes, that's a new version: its status goes back to pending, with zero attempts. Otherwise, on conflict, it just updates the arXiv fields. Running the same day twice kept two hundred forty-seven rows, so it's idempotent.

### B10 · IV — PDFs, Again (2:47–3:07)
> Then PDFs. Docling only goes into the Airflow image, pinned to one version, with CPU-only PyTorch and its models baked in, so it parses BERT fully offline. The API image never gets it. One unsaved Dockerfile made it ten and a half gigabytes. Saved, it's four hundred sixteen megabytes.

### B11 · IV — PDFs, Again (3:07–3:27)
> Adding the PDF columns tested the recipe, and it bit. I dropped the table and restarted the API, and the old schema came back. The API image copies the source in, so a restart runs the old models. Airflow mounts the source, so it sees changes at once. Drop again, rebuild, and the new columns appear.

### B12 · IV — PDFs, Again (3:27–3:44)
> Every paper now carries its own PDF status. A run takes pending papers, plus failures with attempts left, one transaction each, so one bad PDF fails alone. By Friday it parsed three papers by hand, and two more from the DAG.

### B13 · V — The Second Pass (3:44–3:57)
> So what did building it twice buy? No migration machinery. Tests written with the code, not deferred. Docling pinned to one version everywhere. A small API image. And two lost fixes back in the base.

### B14 · VI — When Not To (3:57–4:10)
> When is this the wrong call? If your database holds anything you can't fetch again, like user data or hours of embeddings, keep the migrations. Dropping a table is only free when the source still has it.

### B15 · VII — Verdict (4:10–4:20)
> So that's stage two again: the same pipeline with fewer moving parts, and a base that's actually complete. Next, the daily schedule, rebuilt the same way.

### B16 · VII — Verdict (4:20–4:44)
> Your turn. Before you add a migration tool, paste this into Claude, with your schema underneath. Here is my database schema and where each table's data comes from, below. Don't change anything. For each table, tell me whether I could rebuild it from its source, and roughly how long that would take. Then ask me which table would hurt most to lose. Notice it's not asking which tool to use. It's asking what your data costs to lose.

### B17 · OUTRO (4:44–4:50)
> A cache needs no migrations. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:10)
> Ciao — this is Rishabh for Humanitarians AI. This week I threw away a working pipeline and built it again, by hand, without migrations. Here's why.

### S01 (0:10–0:18)
> Every table in my database is a copy of arXiv. Drop one, run the ingest again, and minutes later it's back.

### S02 (0:18–0:26)
> So migrations were protecting nothing, and costing a container, a review, and an image rebuild for every change.

### S03 (0:26–0:38)
> Now every entry point creates whatever tables are missing. A schema change is drop, rebuild, re-ingest. Migrations come back when the data gets expensive to recreate.

### S04 (0:38–0:45)
> Rebuilding from stage one exposed two lost fixes, including tests that had never been committed.

### S05 (0:45–0:55)
> Writing tests with the code caught a lazy fake. arXiv sends errors with an XML header, and my fake didn't. A fake has to copy the real response.

### S06 (0:55–1:06)
> Docling lives only in Airflow. One unsaved Dockerfile made the API image ten and a half gigabytes. Saved, it's four hundred sixteen megabytes.

### S07 (1:06–1:15)
> And a restart is not a rebuild. The API copies its code in, so after dropping a table, only a rebuild brought the new columns.

### S08 (1:15–1:24)
> The full version has the real code and a prompt for your own database. Watch it next. Rishabh, for Humanitarians AI.

