# FACTCHECK — The Chat That Remembered What You Forgot

Status: **RESOLVED — fellow reviewed 2026-11-24. Cleared for Gate P (narration lock).**

| # | Beat | Claim (as spoken/shown) | Verdict | Source / derivation | Fix if needed |
|---|---|---|---|---|---|
| 1 | B02/B03 | `rag.py`'s `RegulatoryRAG` is a module-level singleton (`_rag_engine`), reused across every `POST /api/chat` request via `get_rag_engine()` | PASS — verbatim read of `rag.py`'s real `_rag_engine`/`get_rag_engine()` and `routers/chat.py`'s real `rag = get_rag_engine()` call this session | `Regulatory_QA/backend/app/rag.py`; `Regulatory_QA/backend/app/routers/chat.py` | — |
| 2 | B02 | `build_vectorstore()` rebuilds `Chroma.from_documents(..., collection_name="regulatory_feeds", persist_directory=None)` every call, which reads as a fresh isolated in-memory store but isn't — `Chroma.__init__` builds `chromadb.Client(chromadb.config.Settings())` with no client passed, and chromadb's `SharedSystemClient` caches the in-memory system by a settings-derived key, so every "fresh" client in the same process resolves to the same underlying store/collection | PASS — confirmed verbatim against the real pre-fix call in `rag.py`, `G1-VERIFICATION.md`'s own root-cause explanation, and this session's own read of the installed `langchain_community.vectorstores.chroma.Chroma.__init__` source (`inspect.getsource`, captured in `FRICTIONAL.md`) | `Regulatory_QA/backend/app/rag.py`; `G1-VERIFICATION.md`; installed `langchain_community` package source | — |
| 3 | B03 | New documents are added with fresh random UUIDs (no `ids=` passed) — never replacing anything, so every prior call's documents stay in the collection indefinitely for the life of the process | PASS — verbatim from `G1-VERIFICATION.md`'s "The bug" section; `build_vectorstore()`'s real `Chroma.from_documents(...)` call passes no `ids=` argument, confirmed by direct read of `rag.py` | `Regulatory_QA/backend/app/rag.py`; `G1-VERIFICATION.md` | — |
| 4 | B03 | `routers/chat.py`'s `ask_question()` calls `rag = get_rag_engine()`, then `rag.build_vectorstore(feeds)`, then `await rag.query(query.question)` on every request | PASS — verbatim read of `routers/chat.py` this session | `Regulatory_QA/backend/app/routers/chat.py` | — |
| 5 | B04 | The fix: in `build_vectorstore()`, before rebuilding, delete the stale `"regulatory_feeds"` collection via `self.vectorstore._client.delete_collection("regulatory_feeds")`, guarded on `self.vectorstore is not None` (so the first call, with nothing yet to delete, is unaffected); `create_documents()`, chunking, embeddings, and `query()`'s prompt construction/Ollama call are untouched; E1's 10-feed cap and D1/F1's dashboard severity queries are untouched | PASS — matches `G1-VERIFICATION.md`'s "The fix"/"What's NOT touched" sections exactly, and confirmed against the real, current `rag.py` on disk: the guard is present verbatim, `create_documents()`/`query()` unchanged | `Regulatory_QA/backend/app/rag.py`; `G1-VERIFICATION.md` | — |
| 6 | B05 | Live verification: pre-fix, two simulated chat turns (Feed A then Feed B only) leave the collection's document count at 2 after turn 2 (not reset to 1), and a Feed-A-specific `similarity_search` run during the Feed-B-only turn returns Feed A's document; post-fix, the count correctly resets to 1 and the same query returns only Feed B's document | PASS — independently reproduced this session via `verification/verify_vectorstore_leak.py`, run in an isolated venv against the real `chromadb` (1.5.9) + `langchain-community`/`langchain-core` packages (not a mock of the bug's mechanism — `DeterministicFakeEmbedding` stands in only for the embedding model, never for chromadb or `Chroma` itself). 8/8 assertions pass, captured in `verification/verify_vectorstore_leak_output.txt`. Matches `G1-VERIFICATION.md`'s own reported pre-fix/post-fix narrative (collection count 2 -> leak; count resets to 1 -> no leak) | `verification/verify_vectorstore_leak.py`, `verification/verify_vectorstore_leak_output.txt`; `G1-VERIFICATION.md` | — |
| 7 | B06 | Honest limit 1: this session's verification reproduces `build_vectorstore()`'s exact patched logic in an isolated harness using the real chromadb/langchain classes, not the live FastAPI app itself — no server process was up this session | PASS — verbatim from `RUN_LOG.md`'s 2026-11-24 "Open issues" line and `G1-VERIFICATION.md`'s "Verification" section's own framing | `RUN_LOG.md` 2026-11-24; `G1-VERIFICATION.md` | — |
| 8 | B06 | Honest limit 2: `source_distribution`'s own 30-day staleness window, flagged back when F1 closed, remains open and unaddressed — not touched this round | PASS — verbatim from `RUN_LOG.md`'s 2026-11-24 "Open issues" line ("`source_distribution`'s 30-day staleness (flagged in F1) remains open and unaddressed") and `G1-VERIFICATION.md`'s "Ruled out before settling on this bug" section | `RUN_LOG.md` 2026-11-24; `G1-VERIFICATION.md` | — |
| 9 | B06 (implicit) | Other candidates were investigated and ruled out before settling on G1: `/api/feeds/recent`'s 7-day window (dead endpoint, no frontend caller); `published IS NULL` rows (0 of 411 in the live DB) | PASS — verbatim from `G1-VERIFICATION.md`'s "Ruled out before settling on this bug" section; not independently re-verified this session (no live DB connection used for this video, since G1 is an in-process bug, not DB-rooted, per `G1-VERIFICATION.md`'s own framing) — named, not re-derived | `G1-VERIFICATION.md` | — |
| 10 | B07 | Takeaway: "a parameter that says persist_directory: None is a promise about where data lives, not about whether the client underneath it is shared; a 'fresh' store is only as fresh as that client really is" | PASS — editorial framing of the mechanism established in B02-B05, not a new factual claim requiring separate citation | — | — |

## Dramatization check

No beat claims this bug was observed to corrupt a real user's live chat session in production —
B05's numbers are the real, measured results of this session's own live chromadb/langchain harness
run, matching `G1-VERIFICATION.md`'s own independently reported pre-fix/post-fix narrative. B06's
two honest limits (no live running backend/HTTP session this round; `source_distribution`'s own
unaddressed 30-day window) are stated at full weight, not smoothed into a claim that the fix is
fully, end-to-end verified against a running app. No invented statistics beyond what
`G1-VERIFICATION.md` and `RUN_LOG.md` state — the Feed A / Feed B content used in B05's
demonstration is this session's own synthetic verification fixture (not real regulatory-feed
titles or content), clearly scoped as such in `verification/verify_vectorstore_leak.py`'s own
docstring and never presented as real feed data.

## Resolved 2026-11-24

1. Confirmed every quoted code line (the singleton pattern, the pre-fix `build_vectorstore()`
   body, `chat.py`'s `ask_question()` call sequence, and the two-line fix diff) against the real,
   current `rag.py` and `routers/chat.py` on disk and `G1-VERIFICATION.md`, not from memory or
   paraphrase.
2. Confirmed B05's verification numbers by actually writing and running
   `verification/verify_vectorstore_leak.py` this session against the real, installed `chromadb`
   and `langchain-community`/`langchain-core` packages (isolated venv — these packages are not
   installed in the main environment), and cross-checking its output against
   `G1-VERIFICATION.md`'s own independently reported pre-fix/post-fix narrative — both agree
   (collection count stays at 2 and leaks pre-fix; resets to 1, no leak post-fix).
3. Confirmed B06's honest limits (no live-HTTP-session verification this round; the unaddressed
   `source_distribution` window) are carried forward verbatim from `G1-VERIFICATION.md`/
   `RUN_LOG.md`, not re-measured, escalated, or softened this session.
4. Confirmed `/Users/pranavijs/mycroft` was not modified by this session (`git status --short`
   before and after this project's research/verification work shows only the same two
   pre-existing, unrelated `package-lock.json` diffs in other, unrelated components both times —
   see `FRICTIONAL.md`).
5. Confirmed commit `ae470ff` ("G1: delete stale Chroma collection before each vectorstore
   rebuild") sits directly on top of F1's `a7e1628` on `feature/regulatory-intelligence-hardening`
   via read-only `git log --oneline`.

Gate P (narration review) can proceed.
