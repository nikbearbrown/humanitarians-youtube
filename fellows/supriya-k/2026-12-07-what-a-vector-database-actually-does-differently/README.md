# Week 19: What a Vector Database Actually Does Differently

**Date:** 2026-12-07

## Videos
Final masters are on Google Drive (not in git, per repo policy): https://drive.google.com/drive/folders/1hc5iSRgrSYF35AxXHg4GGKxZyQFdrHN7

| File | SHA-256 |
|---|---|
| 2026-12-07-what-a-vector-database-actually-does-differently.mp4 (16:9) | 116e22156c95beb34ff6b8a4e229384ce487c26c6276b0633c64552e05474d5c |
| 2026-12-07-what-a-vector-database-actually-does-differently-vertical.mp4 (9:16) | b4a0a8fb3cf9bde684b156f4c22bf8856e5f6bd2b1335036c6f5b87ae5cb068d |

Verify: `shasum -a 256 <file>` and compare to the hash above.

## Contents
beat_sheet.json, scenes.py (Python), py/ (real demo scripts + saved
outputs: nine school notes stored in one SQLite table with their text and
a real embedding from the local all-MiniLM-L6-v2 model, a vector search
over that same table with the sqlite-vec extension, the closeness score
computed by hand, a question no note answers, and the RAG reel's question
re-run), sql/ (the two exact-match queries and their saved outputs),
PLAN.md, PEDAGOGY.md (signed), FACTCHECK.md, NARRATION-SCRIPT.md,
FRICTIONAL.md.

What a vector database does that a regular one can't: nine school notes,
one SQLite table, one question -- "What snacks does the furry pet enjoy?"
A regular SQL search on the question's words returns the wrong note ("No
pets are allowed on the school bus", because the letters p-e-t sit inside
"pets"). A vector search on the same table returns "Our hamster likes to
eat broccoli and popcorn" at closeness 0.486 with zero words in common;
the bus note scores -0.014. The score is shown being computed by hand
(multiply the two lists of 384 numbers and add them up). The honest limit:
for a question no note answers, SQL returns nothing, while vector search
still returns its closest row (0.286). Every claim is checked against its
source, and every demo actually runs -- verified deterministic and
reproducible.

## Built with
brutalist.art (cli-explainer skill, no persona (voice: Kokoro af_bella))
