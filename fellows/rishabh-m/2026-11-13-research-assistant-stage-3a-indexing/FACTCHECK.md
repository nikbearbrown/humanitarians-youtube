# FACTCHECK — research-assistant-part-9

Status: checked 2026-11-13 by Claude against the Stage 3 doc (`Stage 3 - Keyword Search.md`: Guiding Principles, Part 3A Steps 1–6, 3A Wrap-Up) and the code at commits 0afe7ea..70ba895 (Nov 9–13); signed off by Rishabh.

| # | Beat | Claim (as spoken / shown) | Verdict | Source / derivation | Fix |
|---|---|---|---|---|---|
| 1 | B00 | 803 papers in Postgres, none searchable; copied into OpenSearch so it can always be rebuilt | PASS | "Where Stage 3 Starts" (no index; 803 papers); Principle 1 | — |
| 2 | B02 | Postgres the truth; indexed_at queue; bulk indexer; alias → versioned index; losing the index costs one rebuild | PASS | Principles 1, 3; "The Flow at the End of 3A" | — |
| 3 | B03 | Settings renamed; compose unsaved; containers kept the old name (ignored) and the .env localhost value; localhost inside a container is the container | PASS | Step 1a "Broke" | — |
| 4 | B04 | `_analyze`: english turns LLMs → llm; on names Williams → william, Mary → mari; titles/abstracts english, authors standard | PASS | Step 2 "Checked first" table | — |
| 5 | B05 | Strict mapping: unknown field is an error; 'titel' rejected; real index v1 read through an alias | PASS | Step 2 Decisions + Verify; index.py @8aa2c25 verbatim, one comment wrapped | Labelled |
| 6 | B06 | Needs indexing when changed after last indexed; mark the version read, only if unchanged; a paper edited mid-run stays queued; SQLite compares timestamps as strings | PASS | Step 3 Decisions + "Checked first"; paper.py @0b64832 verbatim, one line wrapped | Labelled |
| 7 | B07 | DROP TABLE silently failed (placeholder user rag_user; psql failed); create_all left the old table; API came up; first query failed; psql now reads names from the container; schema checked first | PASS | Step 3 "Broke" 1 | — |
| 8 | B08 | Bulk, one refresh, bad documents recorded; first run 800 (3 marked, never sent); reset → 803; edited title → 1 re-indexed; count stayed 803 | PASS | Step 4 Decisions + Verify | — |
| 9 | B09 | Indexing a branch right after ingest, not after PDF processing (up to hours); a broken parser can't stop search updating; report waits for both, shows papers waiting; all_done | PASS | Step 5 Decision | — |
| 10 | B10 | Blue-green: new index, no alias; copy all from Postgres while search uses the old; count; atomic swap; catch up; delete old; failure before swap changes nothing | PASS | Step 6 Why + Decisions | — |
| 11 | B11 | First version swapped to an empty index: copy wrote through the alias into the old index; counted sent (803) not landed (0); mypy accepted the unused parameter; unit test mocked search; second typo crashed catch-up | PASS | Step 6 "Broke: the alias was swapped to an EMPTY index" | — |
| 12 | B12 | Count in the new index must equal copied, else delete it and leave the alias; a test captures the bug; after the fix copied 803, alias moved, old deleted | PASS | Step 6 Fix + Verify; indexing.py @70ba895 verbatim (… = omitted) | Labelled |
| 13 | B13 | New test hung: fixes unsaved, ran into a loop over a MagicMock (always truthy), no exit fired | PASS | Step 6 "Broke, second time" | — |
| 14 | B14 | Nobody searching + seconds-long rebuild → delete and recreate; blue-green for live readers; recreating in place = downtime + empty index on failure | EXEMPT / PASS | Editorial judgment; note from "Things Not to Copy" table | Unsourced step count removed |
| 15 | B15 | Verdict lines restate B02–B12 | PASS | as rows above | — |

Omitted by design: the end-state index name, the course reference comparison, Stage 3B.
