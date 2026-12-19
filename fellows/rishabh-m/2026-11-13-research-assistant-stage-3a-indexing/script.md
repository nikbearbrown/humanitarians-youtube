# Count What Landed — script (final, as shot)

Channel claude-hai · Persona Rishabh · Register Plain · Voice Kokoro `af_sarah`
16:9 long cut: 4:46 (286.8s) · 9:16 Short: 0:57 (57.2s)

Timestamps are measured from the locked audio. This is exactly what is spoken in the final render; on-screen props live in `beat_sheet.json`.

## 16:9 — long cut

### B00 · OPEN (0:00–0:15)
> Olá — this is Rishabh for Humanitarians AI. Part nine, and stage three begins. Eight hundred three papers sit in Postgres, and none of them can be searched. This week I copied them into OpenSearch, in a way that can always be rebuilt.

### B01 · OPEN (0:15–0:28)
> Here's the whole video. An atomic alias swap sounds safe, but it's only as safe as the check in front of it. Mine swapped search onto an empty index, until I started counting what had actually landed.

### B02 · I — The Setup (0:28–0:46)
> Here's the shape of the week. Postgres stays the source of truth. A queue in the papers table says which papers need indexing, a bulk indexer copies them, and search reads an alias that points at a versioned index. Lose the index, and it costs one rebuild, never data.

### B03 · I — The Setup (0:46–1:03)
> The first change was a rename, and it bit. I moved the settings to a new variable name, but compose wasn't saved. The containers kept the old name, which settings now ignore, and picked up the local value instead. Inside a container, localhost is the container itself.

### B04 · II — The Mapping (1:03–1:22)
> Before writing the mapping, I asked OpenSearch how it would read real text. The English analyzer turns LLMs into LLM, so a search for either finds both. But on names it's wrong: Williams becomes William, and Mary becomes Mari. So titles and abstracts get English, and authors stay standard.

### B05 · II — The Mapping (1:22–1:37)
> And the mapping is strict. A field the mapping doesn't know is an error, not a guess, so a typo can't quietly create a new field. Because a mapping can't change in place, the real index is version one, and everything reads it through an alias.

### B06 · III — Keeping In Sync (1:37–1:51)
> A paper needs indexing when it changed after it was last indexed. The trick is what gets marked: the version I read, not now, and only if the row still has it. A paper edited mid-run matches nothing, and stays in the queue.

### B07 · III — Keeping In Sync (1:51–2:12)
> Adding that column needed a table drop, and the drop silently didn't happen. I used the placeholder user from the example file, psql failed, and create all saw the old table and left it alone. The API came up fine. The first query failed. Now psql reads the names from the container, and I check the schema first.

### B08 · III — Keeping In Sync (2:12–2:31)
> The indexer sends papers in bulk, refreshes once at the end, and records a bad document without stopping the rest. The first run indexed eight hundred. The other three had been marked by my test, but never sent. Reset, and all eight hundred three went in. Edit one title, and exactly one was re-indexed.

### B09 · III — Keeping In Sync (2:31–2:49)
> In the daily DAG, indexing is a branch, not the end of the line. It runs right after ingestion, and doesn't wait for PDF processing, which can take hours. A broken parser can't stop search from updating. The report waits for both, and shows how many papers are still waiting.

### B10 · IV — The Rebuild (2:49–3:08)
> The rebuild is the escape hatch for a mapping change. Build a new index with no alias, copy every paper from Postgres while search keeps using the old one, check the count, then swap the alias in one atomic step. Catch up anything that changed during the copy, and delete the old index.

### B11 · IV — The Rebuild (3:08–3:27)
> Except the first version had no count, and it swapped search onto an empty index. The copy still wrote through the alias, into the old index. The rebuild counted papers sent, eight hundred three, not papers that landed, zero. Mypy accepted the unused parameter, and the unit test had mocked the search client.

### B12 · IV — The Rebuild (3:27–3:41)
> So the safeguard is in the design now. After the copy, count what's really in the new index. If it doesn't match what was copied, delete the new index and leave the alias alone. A test captures exactly this bug.

### B13 · IV — The Rebuild (3:41–3:55)
> Then the new test hung instead of failing. My fixes weren't saved, so the code ran past the missing check into a loop over a mock. A mock is always truthy, so neither exit condition could ever fire. Save before running.

### B14 · V — When Not To (3:55–4:08)
> When is this too much? If nobody is searching while you rebuild, and rebuilding takes seconds, just delete the index and make it again. Blue-green earns its keep when people are reading during the rebuild.

### B15 · VI — Verdict (4:08–4:19)
> So that's stage three, part one: every paper copied into a search index that can always be rebuilt. Next, searching it, and measuring how good the search really is.

### B16 · VI — Verdict (4:19–4:41)
> Your turn. Paste this into Claude, with your deploy or migration script underneath. Here is a script that swaps something live, below. Don't change it. Find every place where it trusts what it sent instead of checking what arrived, and tell me what would happen if that step silently did nothing. Then ask me which check I'd add first. You're looking for the counts nobody verifies.

### B17 · OUTRO (4:41–4:46)
> Sent is a hope. Landed is a fact. Rishabh, for Humanitarians AI.

## 9:16 — Short

### S00 (0:00–0:09)
> Olá — this is Rishabh for Humanitarians AI. I made eight hundred three papers searchable, and learned to count what actually landed.

### S01 (0:09–0:15)
> Postgres stays the source of truth. The search index is a copy you can always rebuild.

### S02 (0:15–0:23)
> Ask the analyzer first. English stemming helps titles, but turns Williams into William. Names stay standard.

### S03 (0:23–0:29)
> Mark the version you read, not the time you finished, so a paper changed mid-run stays in the queue.

### S04 (0:29–0:35)
> To change the mapping, build a new index, copy everything, and swap the alias in one step.

### S05 (0:35–0:43)
> My first rebuild swapped search onto an empty index. It counted papers sent, not papers that landed.

### S06 (0:43–0:48)
> Now it counts what's really in the new index first. No match, no swap.

### S07 (0:48–0:57)
> The full version has the real code and a prompt for your own deploy scripts. Watch it next. Rishabh, for Humanitarians AI.
