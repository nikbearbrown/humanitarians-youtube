# Sources — The Chat That Remembered What You Forgot

This is a real Project 29 (`mycroft`) engineering report, not a general topic explainer. Every
on-screen claim traces to this week's real fix in the repo, not an external source.

1. **`Regulatory_QA/backend/app/rag.py`** (current/post-fix state) — the real
   `RegulatoryRAG.build_vectorstore()` method: the stale-collection-delete guard
   (`if self.vectorstore is not None: self.vectorstore._client.delete_collection
   ("regulatory_feeds")`), the untouched `Chroma.from_documents(...)` call, the module-level
   `_rag_engine` singleton and `get_rag_engine()`, and the real in-code comment explaining the fix
   and pointing at `G1-VERIFICATION.md`. Read directly from the file on disk this session
   (read-only, not modified). Full path:
   `scripts/mycroft-main/Core_Components/Regulatory_QA/backend/app/rag.py`.
2. **`Regulatory_QA/backend/app/routers/chat.py`** — the real `ask_question()` handler: `rag =
   get_rag_engine()` (the singleton accessor), `rag.build_vectorstore(feeds)`, `await
   rag.query(query.question)`. Confirmed untouched by the G1 fix. Quoted verbatim in B03.
3. **`scripts/regulatory-intel/G1-VERIFICATION.md`** — this week's own write-up of the bug, the
   root-cause mechanism (`persist_directory=None` + chromadb's `SharedSystemClient` caching the
   in-memory client by settings + no `ids=` passed on new documents), the fix diff, and the
   verification narrative (pre-fix turn-2 collection count 2 plus a reproduced leak; post-fix count
   1, no leak). Used verbatim in B02/B03's setup and B04's diff.
4. **`/Users/pranavijs/mycroft/logs/RUN_LOG.md`**, entry dated `2026-11-24` ("Project 29
   regulatory backend: G1 fix") — the Recipe/Inputs/Commands-actions/Outputs/Result/Open-issues
   framing this video's beats follow, including the ruled-out candidates (`/api/feeds/recent`'s
   dead-endpoint 7-day window; `source_distribution`'s already-scoped-out 30-day window;
   `published IS NULL` rows). The "Open issues" line (no live running backend/HTTP session this
   round; `source_distribution`'s staleness still open) is quoted in B06's honest-limit cards.
5. **`verification/verify_vectorstore_leak.py`** and
   **`verification/verify_vectorstore_leak_output.txt`** (this project folder) — the live
   Python harness built and run this session in an isolated venv (scratchpad, not the repo) with
   the real `chromadb` (1.5.9) + `langchain-community`/`langchain-core`/`langchain-text-splitters`
   packages — not installed in this machine's main interpreter. Reproduces
   `build_vectorstore()`'s exact pre-fix and post-fix bodies (copied verbatim into two `StubRAG`
   methods) against two simulated chat turns with disjoint feed content (Feed A, then Feed B
   only). 8/8 assertions pass: pre-fix turn-2 collection count 2 (not reset) with a reproduced
   Feed-A-document leak into the Feed-B-only turn's `similarity_search`; post-fix turn-2 count
   correctly resets to 1, no leak. Used verbatim in B05.
6. **`G1-VERIFICATION.md`**'s own verification section — named, not re-derived, as the source of
   "matches this week's own verification narrative" in B05: the real investigation's pre-fix/
   post-fix collection-count and leak numbers, independently reproduced by this session's own
   harness (item 5 above) rather than copied from the write-up without re-running anything.
7. **`feature/regulatory-intelligence-hardening`, commit `ae470ff`** ("G1: delete stale Chroma
   collection before each vectorstore rebuild") — confirmed via `git log --oneline` to sit
   directly on top of F1's `a7e1628`, read-only, this session. Named in B04/README as the closing
   commit.

No external (non-`mycroft`) sources used. No real third-party product, vendor, or individual named.
No real feed item titles, regulator names, or live-DB rows are shown — this bug is an in-process
state defect, not DB-rooted (per `G1-VERIFICATION.md`'s own framing: "not DB-rooted — this is an
in-process state bug"), so B02-B05 quote code, the singleton/caching mechanism, and this session's
own synthetic Feed-A/Feed-B verification content only — never real regulatory-feed titles or
content.
