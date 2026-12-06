# Beat Sheet (APPROVED — Gate P, 2026-11-24): "The Chat That Remembered What You Forgot"

**Creator:** Sai Pranavi J. | Weekly work video
**Format:** `work-report`, same register as this fellow's prior Project 29 reports
**Phase:** 2 — approved for narration lock / audio generation.

---

## Premise

**What this covers:** a real bug found and fixed this week (G1) in Project 29's regulatory
intelligence backend (`mycroft`), `Regulatory_QA/backend/app/rag.py`'s
`RegulatoryRAG.build_vectorstore()`. D1 (2026-11-03) fixed which column the dashboard's severity
breakdown reads; F1 (2026-11-19) fixed a stale 7-day window that zeroed out the same breakdown.
G1 is a different root cause entirely, in a different component: `rag.py`'s `RegulatoryRAG` is a
module-level singleton (`_rag_engine`), reused across every `POST /api/chat` request
(`routers/chat.py`'s `ask_question()`). Each request calls `build_vectorstore(feeds)`, which
rebuilds the vectorstore from only the currently-selected feeds via `Chroma.from_documents(...,
collection_name="regulatory_feeds", persist_directory=None)`. `persist_directory=None` strongly
implies each call gets an isolated, fresh in-memory store — it doesn't. `langchain_community
.vectorstores.Chroma.__init__` builds a `chromadb.Client(chromadb.config.Settings())` with no
client passed; chromadb's `SharedSystemClient` caches the underlying ephemeral system by a
settings-derived key, so every "fresh" client constructed in the same process resolves to the SAME
underlying in-memory store. `get_or_create_collection("regulatory_feeds")` therefore returns the
same collection every call. New documents get fresh random UUIDs (no `ids=` passed) — never
replacing anything — so every prior call's documents stay in the collection indefinitely, for the
life of the backend process.

**Why it matters:** a completely ordinary multi-turn chat session triggers it — select feeds A, ask
a question, then deselect A, select unrelated feeds B, ask a second question. B's
`similarity_search` now searches a collection containing BOTH A's and B's documents, so a user can
get an answer "about" their newly-selected feeds that's actually quoting content from feeds they
explicitly deselected in a prior turn. The longer the backend runs, the more every turn's feeds
accumulate into every later turn's retrieved context: unbounded in-process memory growth, and
silent degradation of answer relevance/correctness with zero error raised anywhere. Unlike D1/F1
(a stats display disagreeing with itself), this is a correctness bug in actual chat answers.

**The fix:** delete the stale `"regulatory_feeds"` collection before each rebuild — two lines in
`build_vectorstore()`, guarded on `self.vectorstore is not None` so the very first call (nothing to
delete yet) is unaffected.

**What this deliberately avoids:** no claim that this was observed to break a real user's live
chat session in production — this closes a confirmed, reproducible defect, verified via a live
Python/chromadb/langchain harness built and run this session, not an observed end-user incident.
No claim that this was verified against a live running backend process over real HTTP — no server
process was up this session (see `RUN_LOG.md`'s 2026-11-24 "Open issues" line). No claim that
`source_distribution`'s own 30-day staleness window (flagged back in F1) is fixed — it remains open
and unaddressed, named at full weight.

**Source status:** real Project 29 (`mycroft`) engineering fix, closed 2026-11-24 (commit `ae470ff`
on `feature/regulatory-intelligence-hardening`; see `RUN_LOG.md`'s 2026-11-24 entry and
`G1-VERIFICATION.md`). Independently re-verified this session via a live harness
(`verification/verify_vectorstore_leak.py`) built in an isolated venv with the real `chromadb` +
`langchain-community`/`langchain-core` packages (not installed in the main environment), running
`build_vectorstore()`'s exact pre-fix and post-fix bodies against two simulated chat turns with
disjoint feed sets. See `SOURCES.md` and `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + one-line plain-language summary | Narrated, matches program's fixed format |
| B02 Hook | The singleton + `persist_directory=None` + `SharedSystemClient` caching mechanism — the arithmetic that guarantees a shared collection | Verbatim real behavior from `rag.py`/`G1-VERIFICATION.md`/live chromadb source |
| B03 Setup | The real pre-fix `build_vectorstore()` body, the real singleton `get_rag_engine()`/`_rag_engine`, and `routers/chat.py`'s real `ask_question()` call sequence | Verbatim from `rag.py`, `routers/chat.py` |
| B04 Discovery/fix | The real two-line diff adding the `delete_collection` guard, matches `G1-VERIFICATION.md`'s "The fix" exactly | Real diff, not illustrative |
| B05 Verification | This session's own live chromadb/langchain harness results: pre-fix vs. post-fix collection counts and leak/no-leak `similarity_search` outcomes | Real measured results against the real libraries, not illustrative |
| B06 Honest limits | What was NOT verified (no live running backend/HTTP session) and what was NOT touched (`source_distribution`'s 30-day window, flagged in F1) | Full weight, no softening |
| B08 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "The Chat That Remembered What You Forgot" + @HumanitariansAI. No narration.

**B01. Exec summary (~0:04–0:21)**
VO: "Hi, I'm Sai Pranavi J. This video is about a chat backend whose so-called fresh vectorstore
wasn't fresh at all — every rebuild quietly kept every earlier turn's deselected feeds, so a user
could get an answer that was actually quoting documents they'd explicitly removed, turns ago."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:21–0:44)**
VO: "The backend's question-answering engine is a singleton — one instance, shared by every chat
request. Each request rebuilds its search index from scratch, using a setting that reads like
'don't save anything to disk, keep it all in memory, fresh every time.' It isn't fresh. The
library managing that in-memory store caches it by its settings, so every supposedly fresh
instance built in the same running process is actually the same instance, pointing at the same
underlying collection."
Visual: the singleton diagram — one `_rag_engine` instance, many requests in, one shared chromadb
client/collection underneath every "fresh" rebuild — with `persist_directory=None` flagged as the
misleading signal.

**B03. Setup (~0:44–1:14)**
VO: "Here's the real code. One function returns the same singleton instance on every call,
forever. Every chat request calls rebuild on that same instance. Rebuild just creates a new set of
documents in the same named collection — no ID assigned to the new documents, and nothing from
before ever deleted. New documents get random IDs and get appended. Nothing is ever replaced."
Visual: the real pre-fix `build_vectorstore()` body, the real `_rag_engine`/`get_rag_engine()`
singleton, and `routers/chat.py`'s real `ask_question()` call sequence (`rag = get_rag_engine()`,
`rag.build_vectorstore(feeds)`, `await rag.query(...)`), shown verbatim.

**B04. Discovery and fix (~1:14–1:36)**
VO: "The fix is two lines: before rebuilding, if a search index already exists, delete the stale
collection first, then build the new one. Turning feed content into chunks, the embeddings, and
the prompt sent to the language model are all untouched. So is the chat endpoint's ten-feed cap
from last week's fix, and the dashboard's severity queries from the two fixes before that. This
only clears stale state between calls."
Visual: the real two-line diff adding the `delete_collection` guard, plus a note on what was
deliberately left alone.

**B05. Verification (~1:36–2:05)**
VO: "I reproduced this with the real underlying libraries, in an isolated environment. Two
simulated chat turns: select Feed A, ask a question. Deselect Feed A, select only Feed B, ask a
new question. Before the fix: the collection's document count after turn two was two, not one —
and a Feed-A-specific search run during the Feed-B-only turn returned Feed A's document. After the
fix: the count correctly reset to one, and the same search returned only Feed B. Eight out of
eight assertions pass."
Visual: the real before/after table from this session's own live verification run — collection
counts 1/2 versus 1/1, and the leaked/not-leaked `similarity_search` outcome for each.

**B06. Honest limits (~2:05–2:33)**
VO: "Two honest limits. First: this was verified by reproducing the fix's exact logic in an
isolated harness, using the real underlying libraries — not by running the actual, live backend
over a real network connection. No server process was up this session. Second: a separate
thirty-day staleness window, flagged when last week's fix closed, is still open and unaddressed —
not touched this round."
Visual: 2 honest-limit cards, side by side, full weight, no softening language.

**B07. Takeaway (~2:33–2:44)**
VO: "A setting that says don't save to disk is a promise about where data lives, not about whether
the thing managing it is shared. A fresh store is only as fresh as what's underneath it — and a
shared client remembers every turn you forgot to clear."
Visual: statement card.

**B08. Sign-off (~2:44–2:46)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J..

---

## Production Gate Self-Check (pre-review)

- [ ] B02/B03's quoted singleton pattern, `persist_directory=None` call, and chromadb
      `SharedSystemClient` mechanism shown verbatim, match the real pre-fix `rag.py`/`chat.py` on
      disk
- [ ] B04's diff matches the real committed fix exactly (per `G1-VERIFICATION.md`, commit
      `ae470ff`)
- [ ] B05's numbers are real measured results from this session's own live chromadb/langchain
      harness run, not illustrative; matches `G1-VERIFICATION.md`'s own reported pre-fix/post-fix
      behavior (collection count 2 -> leak; collection count reset to 1 -> no leak)
- [ ] B06's honest limits kept at full weight, not softened: no live running backend/HTTP session
      this round; `source_distribution`'s own unaddressed 30-day window (F1)
- [ ] Silent title card present; brand/fellow sign-off card present
- [ ] No claim that this was observed to break a real user's live session in production — this
      closes a confirmed, reproducible defect, verified via live harness replication, not an
      observed incident

**Estimated runtime:** ~2:46 (draft estimate; real timing measured after Kokoro audio generation,
per the toolkit's audio-first rule — see `SHOTLIST.md` for the measured total).

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-11-24. See `FACTCHECK.md`. Cleared to
generate Kokoro audio and proceed to previz.
