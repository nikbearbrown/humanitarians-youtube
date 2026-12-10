# FACTCHECK — Shared Mutable State in Singletons

**Status: RESOLVED — 2026-11-24.** General AI/software-reliability topic explainer, not a report
of a live incident. Confirmed distinct from this fellow's ten prior videos. The ONE real-world tie-in
(B06) names a real, already-fixed bug (G1) from this week in a reference project, confirmed by
direct source read, not from the build brief's summary alone. The ONE quantified demo
(`verification/singleton_leak_demo.py`) is a real, reproducible local run using the real `chromadb`
library, captured verbatim in `verification/demo_output.txt`.

## 1. Core mechanism — "a singleton that looks fresh but isn't" (B02, B04, B05)

**Claim:** a singleton — one object instance built once and reused across every request a process
handles — is efficient precisely because it's reused, but "reused" and "reset" are different
properties. A method that appears to rebuild fresh state (e.g., constructing a new local object,
passing `persist_directory=None` or similar "no persistence" flags) can still carry forward
contamination if the resource it wraps caches itself by some identity/key independent of the
Python object's own reference — the wrapper looks fresh; the thing it wraps is the same shared
resource underneath.

**Status:** generically true and well-documented software engineering knowledge — the
distinction between object identity and resource identity is a standard caveat for any library
that does its own internal connection/session/system pooling or caching (database connection
pools, HTTP client session reuse, in-memory cache singletons, and — concretely, verified this
week — `chromadb`'s `SharedSystemClient`, which caches the underlying in-memory "System" by a
hash of its `Settings` object, not by the identity of whatever `chromadb.Client()` instance
requested it). Not a claim about any specific vendor's current behavior being universal — it is
illustrated with one real, reproducible local demo (see #4 below) plus one real, already-fixed,
named example (see #3 below).

## 2. The 3-question framework — "Trace the Constructor / Name the Boundary / Watch for Silence" (B03, B07)

**Claim:** three questions for auditing a singleton that serves independent requests:
1. Trace the Constructor — when a method call looks like it builds something fresh, does the
   object it returns actually come from an independent resource, or does a library underneath
   cache by some key you don't control and hand back the same shared thing regardless?
2. Name the Boundary — explicitly decide whether a given piece of state is request-scoped or
   process-scoped; don't let a method name like `build`/`rebuild` or a constructor call imply the
   answer.
3. Watch for Silence — when state from one call leaks into the next, does anything error, or does
   it just keep returning plausible-looking output while quietly getting worse? This bug class is
   specifically insidious because nothing throws; the only way to catch it is comparing what a
   call *should* retrieve against what it *actually* retrieves.

**Status:** this is this video's own original pedagogical framing (not a published external
standard; no citation implying one exists is made on screen or in narration). It is a reasonable,
internally consistent synthesis of a real, common failure pattern in long-lived service processes
(web backends, model-serving processes, long-running workers) — consistent with the general
software-engineering literature on singleton lifecycle hazards, statelessness assumptions in
request handlers, and third-party library connection pooling gotchas. Framed on screen purely as
"a test," never as an industry-standard or peer-reviewed framework.

## 3. Real-world tie-in — mycroft's `rag.py`, G1, ALREADY FIXED (B06)

**Claim:** `mycroft`'s `Regulatory_QA` backend (`Core_Components/Regulatory_QA/backend/app/rag.py`)
has a module-level `RegulatoryRAG` singleton (`_rag_engine`) whose `build_vectorstore()` method
looked like it created a fresh, isolated, in-memory Chroma vectorstore on every call
(`Chroma.from_documents(..., persist_directory=None)`), but actually reused the same underlying
in-memory chromadb collection across calls, because chromadb's `SharedSystemClient` caches the
underlying system by its `Settings`, independent of the Python object's own identity — so
`get_or_create_collection("regulatory_feeds")` returned the same collection every call, and
documents from prior, unrelated chat turns accumulated in it indefinitely. This was found and
fixed THIS WEEK (G1) — the fix is a one-line explicit teardown:
`self.vectorstore._client.delete_collection("regulatory_feeds")` before rebuilding.

**Status — CONFIRMED by direct source read, not assumed from the brief:**
- Read `G1-VERIFICATION.md` (`/Users/pranavijs/mycroft/scripts/regulatory-intel/G1-VERIFICATION.md`)
  directly, in full, before writing this beat.
- Read the LIVE `rag.py` source directly
  (`/Users/pranavijs/mycroft/scripts/mycroft-main/Core_Components/Regulatory_QA/backend/app/rag.py`)
  and confirmed `build_vectorstore()` ALREADY carries the fix in the current source (read-only
  reference; nothing in `mycroft` was modified by this build):
  ```python
  # chromadb's SharedSystemClient caches the in-memory store by settings,
  # so persist_directory=None does NOT give each call a fresh collection -
  # "regulatory_feeds" is the same collection every time, and prior calls'
  # documents (random UUIDs, never replaced) stay in it and leak into later,
  # unrelated chat turns' similarity_search results. Drop the stale
  # collection before rebuilding - see G1-VERIFICATION.md.
  if self.vectorstore is not None:
      self.vectorstore._client.delete_collection("regulatory_feeds")

  self.vectorstore = Chroma.from_documents(
      documents=documents,
      embedding=self.embeddings,
      collection_name="regulatory_feeds",
      persist_directory=None
  )
  ```
- B06 frames this EXPLICITLY as "a real, already-fixed example from this week" — never as a live
  bug in mycroft, and never implying the fellow is currently debugging it. `mycroft/` is
  read-only reference for this entire build; no file inside it was modified.

## 4. The ONE quantified demo — `verification/singleton_leak_demo.py` (B04/B05 numbers)

**Claim (on screen, B04/B05):** a naive "looks fresh" singleton pattern accumulates a stale
document across two independent requests (collection count 2 instead of 1, and a query during
request 2 returns both the current and the stale prior-request document), while an otherwise
identical pattern with one added explicit-reset line resets correctly (count 1, query returns
only the current request's document).

**Status:** backed by a real, reproducible local run. `verification/singleton_leak_demo.py`
defines two small classes (`NaiveRebuildStore`, `ExplicitResetStore`) using the real `chromadb`
1.5.9 library (same library family `rag.py` sits on top of via langchain's `Chroma` wrapper),
simulates exactly two sequential "requests" against a module-level singleton instance of each
class, and prints real collection counts and real `similarity_search`-style query results.
`verification/demo_output.txt` captures one real run verbatim (re-run once to avoid a one-time
~79MB ONNX-model-download progress bar polluting the captured text — see `FRICTIONAL.md` — both
runs produced identical results). All four `assert` statements in the script passed. No number
shown on screen is hypothetical or hand-written; every number traces directly to this captured
file.

## 5. Distinctness from this fellow's prior videos

This is a distinct topic from all prior videos in this series, including the two most topically
adjacent: **not embedding model staleness**
(`2026-11-19-embedding-model-staleness` — a single stored vector INDEX silently containing
vectors from two incompatible geometries after a model swap; that video's mechanism is about
embedding-space incompatibility, not about object lifecycle/scope) and **not context window
limits** (`2026-11-13-context-window-limits` — a request-time token-budget capacity ceiling). This
video's mechanism is specifically about object/process lifecycle: a singleton meant to serve many
independent requests accumulating state ACROSS those requests because nothing explicitly enforces
a reset boundary — a distinct failure class from either prior video, even though B06's real-world
tie-in (mycroft's `rag.py`) happens to live in the same file that an earlier build (G1) also used
as its own illustration for ITS bug. (The embedding-model-staleness video's B06 cited the SAME
`rag.py` as an example of a design choice that *sidesteps* embedding staleness by never persisting
an index — that is a different claim about the same file, not a contradiction: this video's claim
is about the vectorstore's identity/caching behavior on rebuild, a bug that existed independent of
whether the index was ever persisted to disk.)

## 6. Verbatim accuracy check (on-screen code quote, B06)

Every quoted line in B06 is copied verbatim from the real source file, confirmed by direct read
immediately before finalizing `scenes.py`:
`/Users/pranavijs/mycroft/scripts/mycroft-main/Core_Components/Regulatory_QA/backend/app/rag.py`,
`build_vectorstore()` method (both the pre-fix shape described in `G1-VERIFICATION.md`'s diff and
the current, already-fixed live source). `mycroft/` was read-only reference throughout; nothing
inside it was modified by this build.
