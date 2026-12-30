# PROMPTS — idempotent-pipelines

Beat-prefixed prompts for open slots.

**No open slots.** All 8 beats are filled by Remotion compositions rendered via
`runtime/scripts/remotion_scenes.py`; none needs a generated still, an AI video beat or a
pantry asset. Recorded below is the pattern and prop contract each beat is rendered from.

**BOUT pattern change:** `ClaudeTitleOutro` (hardcodes `@NikBearBrown`) → `HaiTitleOutro` (@HumanitariansAI), by author request. B03/BVDT changes: see FACTCHECK.md.

## B00 — ClaudeComposerAsk (ask)

```json
{
  "topic": "RUN IT TWICE, GET THE SAME ANSWER",
  "segment": "AI/STEM Explainer",
  "greeting": "Hello, this is Amruta",
  "command": "# job fails, retries, succeeds...",
  "runningText": "...and revenue is now double",
  "output": [
    "Nightly job fails halfway",
    "Scheduler retries it",
    "Retry succeeds",
    "Dashboard shows double revenue"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B01 — ClaudeComposerAsk (bluf)

```json
{
  "topic": "THE ONE-BREATH VERSION",
  "segment": "BLUF",
  "greeting": "In short",
  "command": "# idempotent: run twice == run once",
  "runningText": "append blindly → duplicates on every rerun",
  "output": [
    "Reruns are normal: retries, backfills, mistakes",
    "Blind append = duplicates every rerun",
    "Replace or merge by key = safe rerun",
    "Assume every job will run twice"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B02 — ClaudeComposerAsk (illustrate)

```json
{
  "topic": "THE EXAMPLE · THE DOUBLE LOAD",
  "segment": "Illustrate",
  "greeting": "The example",
  "command": "# INSERT yesterday's orders",
  "runningText": "run 1: half loaded, timeout. run 2: all loaded.",
  "output": [
    "Run 1 inserts half the orders, then times out",
    "Retry inserts all the orders",
    "First half now appears twice",
    "Every total downstream is wrong"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## B03 — ClaudeCodeBeat (mechanism)

```json
{
  "title": "orders.sql",
  "code": "-- NOT idempotent. run twice: 6 rows, revenue 200 (should be 3, 100)\nINSERT INTO orders SELECT * FROM staging;\n\n-- option 1, overwrite the partition. run twice: 3 rows, 100\nDELETE FROM orders WHERE order_date = '2026-12-18';\nINSERT INTO orders SELECT * FROM staging\n  WHERE order_date = '2026-12-18';\n\n-- option 2, merge (upsert) on unique order_id. run twice: 3 rows, 100\nINSERT INTO orders SELECT * FROM staging WHERE true\n  ON CONFLICT(order_id) DO UPDATE SET amount = excluded.amount;\n-- executed in SQLite 3.41 on 3 staged orders; counts are measured",
  "language": "sql",
  "largeText": true
}
```

## B04 — ClaudeComposerAsk (consequence)

```json
{
  "topic": "THE CONSEQUENCE · QUIET DUPLICATES",
  "segment": "Consequence",
  "greeting": "Why it matters",
  "command": "# duplicates don't crash anything",
  "runningText": "they just make every number wrong",
  "output": [
    "Metrics get inflated",
    "Training data double-counts records",
    "Found weeks later, if ever",
    "Everything downstream already used it"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BVDT — ClaudeVerdictArtifact (verdict)

```json
{
  "artifactTitle": "Run It Twice, Get the Same Answer",
  "artifactHeading": "Every job reruns — make reruns harmless",
  "artifactLines": [
    "Idempotent means running a job twice gives exactly the same result as running it once.",
    "Blind inserts and appends create duplicate rows on every retry, backfill or rerun.",
    "The fix: overwrite the whole partition, or merge on a real unique key like order ID.",
    "Then test it: run the job twice on the same input and compare row counts and totals."
  ],
  "textScale": 1.3
}
```

## BHTF — ClaudeComposerAsk (your turn)

```json
{
  "topic": "YOUR TURN",
  "segment": "Run it twice",
  "greeting": "Your turn.",
  "command": "# find the write step in one pipeline",
  "runningText": "run it twice, compare row counts",
  "output": [
    "1. Find the step that writes data",
    "2. Plain insert or append?",
    "3. Run the job twice on the same input",
    "4. Counts differ? You found the bug early"
  ],
  "folderLabel": "@HumanitariansAI"
}
```

## BOUT — HaiTitleOutro (outro)

```json
{
  "title": "Run It Twice, Get the Same Answer",
  "slug": "idempotent-pipelines"
}
```
