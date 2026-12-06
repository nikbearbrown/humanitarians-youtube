# Beat Sheet (APPROVED — Gate P, 2026-11-24): "Shared Mutable State in Singletons: Reused Isn't Reset"

**Creator:** Sai Pranavi J. | Weekly STEM video (general AI/ML/software-reliability topic
explainer, distinct from the weekly project-update report)
**Format:** `ai-explainer`, framework-first teaching structure (same register as this fellow's
prior STEM videos: hallucination, tokenization, lost-in-the-middle, chain-of-thought
faithfulness, calibration, in-context learning limits, Goodhart's Law / proxy metrics, context
window limits, embedding model staleness)
**Phase:** 2 — approved for narration lock / audio generation. Generic worked example plus one
real, already-fixed, named example from this week — see `FACTCHECK.md`.

---

## Premise

**What this covers:** a reusable 3-question test — "Trace the Constructor / Name the Boundary /
Watch for Silence" — for reasoning about shared mutable state in singletons: a singleton (one
instance shared across every request a process handles — common for expensive-to-construct
objects like ML model wrappers, DB connection managers, or vector-store engines) is efficient
precisely because it's reused, but "reused" and "reset" are different properties, and code often
assumes resetting happens implicitly when it doesn't. A method on the singleton that looks like it
rebuilds fresh state can still carry forward contamination if the underlying library/resource it
wraps caches by some identity/key independent of the object reference — the caller's own object
looks fresh; the thing it wraps is the same shared resource underneath. Teaches the test before any
example, walks it through a worked example (a generic, invented-for-teaching naive singleton whose
`rebuild()` method looks isolated but isn't, demonstrated with a REAL, reproducible local run — not
a hypothetical), stress-tests it against a falsifiability case where the identical scenario, same
singleton shape, same underlying library, does NOT silently contaminate because one explicit reset
step enforces the request boundary, ties the mechanism to a real, already-fixed bug found this
week in this fellow's own reference project's retrieval backend (`mycroft`'s `rag.py`, G1 — framed
strictly as "already fixed," never a live bug report), and closes on a concrete audit task the
viewer can run today against any singleton they already maintain.

**What this deliberately avoids:** this is not a report of the fellow's own engineering work on a
live incident — G1 was found and fixed by a separate engineering pass this week, and this video's
real-world tie-in is reported honestly as an already-resolved, historical example, not as ongoing
debugging. This is also a distinct topic from eleven earlier videos in this series: **not
hallucination** (fabrication), **not tokenization** (how text is chunked), **not
lost-in-the-middle** (position within content that DOES fit), **not chain-of-thought
faithfulness** (whether a stated reasoning trace caused the answer), **not calibration**
(confidence vs. accuracy), **not in-context learning limits** (what a prompt alone can teach),
**not Goodhart's Law / proxy metrics** (a tracked number diverging from its real target), **not
context window limits** (a fixed token-budget capacity ceiling — a request-time limit, not an
object-lifecycle question), **not embeddings generally** (what similarity means within one
space), and **not embedding model staleness**
(`2026-11-19-embedding-model-staleness` — a single stored vector INDEX silently containing vectors
from two incompatible embedding-model geometries after a model swap; that mechanism is about
embedding-space incompatibility, this video's mechanism is about object/process lifecycle and
state ownership, a different failure class entirely, even though both videos' real-world tie-ins
happen to reference the same reference-project file for two unrelated reasons — see
`FACTCHECK.md` #5).

**Real-world tie-in (named directly, kept strictly honest — an ALREADY-FIXED example from this
week, not a live bug report):** this fellow's own reference project's retrieval code,
`rag.py` in the `mycroft` repo's `Regulatory_QA` backend
(`Core_Components/Regulatory_QA/backend/app/rag.py`), has a module-level `RegulatoryRAG` singleton
(`_rag_engine`) whose `build_vectorstore()` method looked like it created a fresh, isolated,
in-memory Chroma vectorstore on every call (`Chroma.from_documents(..., persist_directory=None)`)
— but actually reused the same underlying in-memory chromadb collection across calls, because
chromadb's `SharedSystemClient` caches the underlying system by its `Settings`, independent of the
Python object's own identity. Documents from earlier, unrelated chat requests accumulated in the
collection indefinitely. This was found and fixed this week (G1): one explicit line, deleting the
stale collection before rebuilding. Confirmed directly by reading the live source before building
this video (it already carries the fix) — not assumed from a summary; see `FACTCHECK.md` and
`SOURCES.md`.

**Source status:** general AI/ML/software-reliability topic explainer, illustrated with one real,
reproducible local demo (`verification/singleton_leak_demo.py` and its captured real output,
`verification/demo_output.txt`) using the real `chromadb` library — the same library family behind
the real, already-fixed G1 bug. See `FACTCHECK.md`.

---

## Legibility Contract (what's on screen at each claim)

| Beat | On-screen artifact | Legibility note |
|---|---|---|
| B00 Title | Title card, silent | No narration |
| B01 Exec summary | Fellow name + one-line plain-language summary | Narrated, opens with the required "Hi, I'm Sai Pranavi J., this video is about..." line |
| B03 Framework | All 3 tests shown together as a checklist, before any example | Framework-first |
| B04 Worked example | The singleton, two requests, the collection count going from 1 to 2, and the stale document surfacing in request 2's query, all visible together, tagged "LOOKS FRESH — ISN'T" | The real demo numbers (count 1 → 2, leaked ids) must be visible together so the mechanism is legible, not just asserted |
| B05 Falsifiability | The identical two-request scenario with one explicit reset step added, tagged "EXPLICIT RESET — NOTHING LEAKS" | Visibly different resolution from B04, same real demo's second run |
| B06 Real-world note | Verbatim-quoted lines from `rag.py`, clearly cited by file, framed as an already-fixed example, not a live bug | Exact source text, double-checked against the real file |
| B07 Scaffolded task | The 3 tests restated as a concrete, runnable checklist | Actionable, not a restatement of B03 |
| B09 Sign-off | Brand card | @HumanitariansAI, in for Sai Pranavi J. |

---

## Beats

**B00. Title (silent, ~0:00–0:04)**
Visual: title card — "Shared Mutable State in Singletons: Reused Isn't Reset" + @HumanitariansAI.
No narration.

**B01. Exec summary (~0:04–0:20)**
VO: "Hi, I'm Sai Pranavi J. This video is about shared mutable state in singletons, why a single
object built once and reused across every request a process handles can silently carry state from
one call into the next, even when every call looks like it got something fresh, and three checks
for catching it before it corrupts someone else's request."
Visual: name card, one-line summary text on screen as it's spoken.

**B02. Hook (~0:20–0:44)**
VO: "A singleton is one instance of some expensive-to-build object, shared across every request a
process handles, a model wrapper, a database connection manager, a vector store engine. That
sharing is the entire point, you build it once. But reused and reset are two different things, and
code quietly assumes the second happens whenever the first does. A method that looks like it
rebuilds fresh state can still sit on top of a resource that caches itself by some key that has
nothing to do with your own object's identity."
Visual: a generic "ONE SINGLETON. MANY REQUESTS." panel — one instance box, multiple request
arrows feeding in — then an overlay posing the real question: reused, or actually reset?

**B03. Framework (~0:44–1:16)**
VO: "Here's the test, before any example, three questions. One, trace the constructor: when a
method looks like it builds something brand new, does the object it returns actually come from an
independent resource, or does a library underneath cache by some key you don't control, and hand
back the same shared thing no matter how fresh your own wrapper looks? Two, name the boundary:
decide explicitly, is this particular piece of state scoped to one request, or to the whole
process's lifetime? Don't let a method name like build, or a constructor call, imply the answer for
you. Three, watch for silence: when state from one call leaks into the next, does anything error
anywhere, or does it just keep handing back plausible-looking answers while quietly getting worse?"
Visual: checklist card, all 3 tests shown together (Trace the Constructor / Name the Boundary /
Watch for Silence).

**B04. Worked example (~1:16–1:48)**
VO: "Picture a singleton wrapping a vector store, built once when the process starts, reused for
every request after. Its rebuild method constructs a brand-new client object every single call,
that part really is fresh. Request one indexes one document, and the collection count comes back
one, exactly as expected. Request two swaps in a completely different, unrelated document. The
count comes back two, not one. The old document never left. A query about the first document's
topic, run during the second, unrelated request, still finds it, sitting right there next to the
new one. Nothing crashed. Nothing warned. The method name said rebuild, the object looked brand
new, and the answer was contaminated anyway."
Visual: the singleton, the two requests, the collection count ticking from 1 to 2, and the stale
document surfacing in request 2's query result, tagged "LOOKS FRESH — ISN'T."

**B05. Falsifiability case (~1:48–2:14)**
VO: "Now the case that would break this test if it were sloppy: the identical two requests, the
identical underlying library, the identical constructor call shape. The only difference, before
rebuilding, the singleton explicitly deletes the collection it owns from the previous request.
Request one still comes back with a count of one. Request two comes back with a count of one
again, not two. The same query, run during request two, finds only the current request's document.
Same singleton, same reused instance. The difference is the boundary was named and enforced
explicitly, instead of assumed."
Visual: the identical two-request scenario as B04, with one explicit reset step added, tagged
"EXPLICIT RESET — NOTHING LEAKS" instead of a silent contamination.
*[Stress-tests the framework against a naive "any singleton that gets reused always silently
contaminates" over-trigger — the only variable changed from B04 is whether an explicit reset
happened before rebuilding.]*

**B06. Real-world note (~2:14–2:40)**
VO: "Here's a real, already-fixed example from this week, not a live bug. A reference project's
own retrieval backend holds a single RAG engine, built once, reused across every chat request. Its
rebuild method looked like it created an isolated, from-scratch vector store every call, persist
directory set to none, a brand new local variable. It didn't. The vector database library
underneath caches its in-memory system by settings, independent of the Python object's own
identity, so the same collection name kept coming back every time, and documents from earlier,
unrelated chat turns stayed in it indefinitely. The fix was one explicit step: before rebuilding,
delete the collection you own from the previous call."
Visual: verbatim-quoted lines from `rag.py`, cited by file, framed clearly as an already-fixed
example from this week.

**B07. Scaffolded task (~2:40–3:06)**
VO: "Here's something to check today. Find every singleton in your own code, the model wrapper,
the connection manager, the engine built once at start-up. For each one, ask, does any method that
looks like it builds something fresh actually get it from a resource that caches by its own key?
Is each piece of state inside it explicitly scoped to one request, or just implicitly left for the
whole process? And if two calls' state did get mixed, would anything actually error, or would it
just quietly answer worse? If you can't answer that second question with a name, not a guess,
that's the one to fix first."
Visual: the 3 tests restated as a checklist card.

**B08. Takeaway (~3:06–3:22)**
VO: "A singleton being reused and a singleton being reset are two different properties. Identity
doesn't imply independence, especially when a library underneath does its own caching you don't
control. Code that assumes the second because it got the first stays wrong until someone compares
what a call should see against what it actually returns."
Visual: statement card.

**B09. Sign-off (~3:22–3:24)**
VO: "Explained with Claude Code."
Visual: brand card — @HumanitariansAI, in for Sai Pranavi J.

---

## Production Gate Self-Check (pre-review)

- [x] Framework (B03) shown fully, before any example
- [x] B04's real demo numbers (count 1 → 2, leaked ids) all visible together, mechanism legible
      without narration alone
- [x] Falsifiability case (B05) uses the SAME real demo's second run — a genuinely different,
      explicit-reset case, not a strawman — and is visibly distinct from B04's silent-contamination
      resolution
- [x] Real-world note (B06) is verbatim-accurate against the actual `rag.py` source (confirmed by
      direct read, not the brief's summary), clearly framed as an already-fixed example from this
      week, never a live bug report
- [x] Scaffolded task (B07) is a concrete, runnable action, not a restatement of B03
- [x] Silent title card present; brand/fellow sign-off card present
- [x] Worked example and stress-test case both backed by one real, reproducible demo run, reported
      honestly as exactly that — not a general benchmark
- [x] Distinct from eleven prior videos in this series, including the adjacent embedding-model-
      staleness and context-window-limits videos, with the shared-file note documented in
      `FACTCHECK.md`

**Runtime:** see `SHOTLIST.md` for the measured, pipeline-used per-beat durations and total.

---

## Gate P — approved

Fellow reviewed and approved this beat-by-beat outline 2026-11-24. See `FACTCHECK.md`. Cleared to
generate Kokoro audio and proceed to previz.
