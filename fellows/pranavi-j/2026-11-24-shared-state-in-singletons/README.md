# Weekly STEM Video: Shared Mutable State in Singletons — Reused Isn't Reset

**Fellow:** Sai Pranavi J.
**Series:** Humanitarians AI Fellows — Weekly STEM Video (`ai-explainer`)
**Source status:** General AI/ML/software-reliability topic explainer, not a report of a live
incident. Describes a well-documented, generic fact about singleton lifecycle/state-boundary
hazards qualitatively, backed by one real, reproducible local demo using the real `chromadb`
library. Names one real, ALREADY-FIXED bug (G1, found and fixed this week) in a reference
project's retrieval backend (`mycroft`'s `rag.py`) as an honest, historical illustration —
confirmed by direct source read, never a live bug report. See `FACTCHECK.md` and `SOURCES.md`.

## Watch

- Landscape (4K 16:9): `deliverables/landscape/SharedStateSingletons_SaiPranaviJ.mp4` — [Drive folder](https://drive.google.com/drive/folders/1cH-byk47zH7AIECnti9AeoTkh0xMVkfC)
- Vertical (4K 9:16): `deliverables/vertical/SharedStateSingletons_SaiPranaviJ.mp4` — [Drive folder](https://drive.google.com/drive/folders/1phglygf36x-FyiFm5qXOC8G1-tjoSCND)

This video teaches a reusable 3-question test — **Trace the Constructor / Name the Boundary /
Watch for Silence** — for reasoning about shared mutable state in singletons: a singleton (one
instance shared across every request a process handles — common for expensive-to-construct
objects like ML model wrappers, DB connection managers, or vector-store engines) is efficient
precisely because it's reused, but "reused" and "reset" are different properties, and code often
assumes resetting happens implicitly when it doesn't. The framework is taught in full before any
example, walked through a worked example (a naive singleton whose `rebuild()` method looks like it
creates fresh state every call but actually leaves prior state in place, demonstrated with a real,
reproducible local run — not a hypothetical), stress-tested against a falsifiability case where the
identical scenario does NOT silently contaminate because one explicit reset step enforces the
request boundary, tied to a real, already-fixed bug found this week in a reference project's actual
retrieval code, and closed with a concrete audit task the viewer can run today against any
singleton they already maintain.

## What this covers (and what it deliberately leaves out)

Covered: a hook showing a generic "one singleton, many requests" panel, posing the video's real
question — reused, or actually reset? (B02); all 3 tests shown together, before any example (B03);
a worked example (B04) where a naive singleton's `rebuild()` method looks isolated but isn't,
demonstrated with a real local run (request-2 collection count climbing from 1 to 2, a stale
document leaking into an unrelated request's query result), tagged "LOOKS FRESH — ISN'T"; a
falsifiability case (B05) using the SAME real demo's second run, where one explicit reset step
keeps the count at 1 and nothing leaks, tagged "EXPLICIT RESET — NOTHING LEAKS"; a real-world note
(B06) naming and verbatim-quoting a reference project's actual, already-fixed retrieval code as an
honest, historical illustration, not a live bug report; a concrete audit task distinct from the
framework card (B07); and a closing takeaway.

Deliberately left out: this is not a report of any ongoing engineering work, and the only
quantified figures anywhere in this video come from this build's own real, reproducible local demo
(`verification/`), reported as two real runs of the same script, not a general benchmark claim.
This is also a distinct topic from eleven adjacent, already-covered videos in this series — see
`FACTCHECK.md`/`SOURCES.md` for the full list, including the closest two: the embedding-model-
staleness video (`2026-11-19-embedding-model-staleness`, a single stored vector INDEX silently
containing vectors from two incompatible embedding-model GEOMETRIES — a different failure class
from this video's object/process-lifecycle mechanism, even though both videos' real-world tie-ins
reference the same `rag.py` file for two unrelated reasons) and the context-window-limits video
(`2026-11-13-context-window-limits`, a request-time token-budget capacity question, not an
object-lifecycle question).

## Real, reproducible evidence (not hypothetical numbers)

`verification/singleton_leak_demo.py` (output captured verbatim in `verification/demo_output.txt`
from a real run on 2026-11-24) defines two small classes using the real `chromadb` 1.5.9 library —
`NaiveRebuildStore` (the bug pattern: `rebuild()` constructs a new client object every call, but
chromadb's `SharedSystemClient` caches the underlying system by settings, independent of the
Python object's own identity) and `ExplicitResetStore` (the fix pattern: one explicit
`delete_collection()` call before rebuilding) — and simulates two sequential "requests" against a
module-level singleton instance of each, mirroring a real, already-fixed bug (G1) found this week
in a reference project's RAG backend. Real measured results: `NaiveRebuildStore`'s request-2
collection count comes back **2** (not reset to 1), and a Feed-A-specific query run during a
Feed-B-only request returns **both** `['feedA-doc1', 'feedB-doc1']` — the leak, reproduced
concretely with chromadb's own real nearest-neighbor search. `ExplicitResetStore`'s request-2 count
comes back **1**, and the same query returns only `['feedB-doc1']` — no leak. See
`verification/demo_output.txt` for the full real output and `FRICTIONAL.md` for how this evidence
was found and verified, including one honest piece of friction (a one-time ~79MB model download
polluting the first captured run, fixed by re-running once the model was cached).

## Production state

- Plan: **approved (Gate P)** — signed 2026-11-24
- Fact-check gate: **resolved** — see `FACTCHECK.md`
- Narration approval: **approved** — Kokoro `af_bella`, cleared 2026-11-24
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole series
- Previz: **complete** — 10/10 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `SharedStateSingletons_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  h264/aac, 285.541667s (6853 frames)**. GATE V on the true clean master (verified directly, not
  the review slate): **0 BLOCKER, 0 MAJOR.**
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `SharedStateSingletons_SaiPranaviJ.mp4` — **2160x3840, 24fps, h264/aac, 285.541667s (6853
  frames)** — frame-exact match with the landscape master (not just matching rounded seconds), all
  10 beats kept, no drops, no duration cap. GATE V on the true clean master (verified directly, not
  the review slate): **0 BLOCKER, 0 MAJOR.**
- Publishing: **ready for review, not authorized** — masters stay in this folder only; requires
  fellow/PM sign-off per `brutalist/docs/FELLOWS-SUBMISSION.md`

## Built under the toolkit's new submission spec

Built under the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`, effective
2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review confirming the mechanism, worked example, falsifiability
  case, and the real-world note's verbatim accuracy
- `SOURCES.md` — claim → source mapping
- `SHOTLIST.md` / `PROMPTS.md` — beat-by-beat medium/timing table and pantry/asset status (no
  pantry assets needed — all Manim)
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/singleton_leak_demo.py` / `verification/demo_output.txt` — the real,
  reproducible local demo and its captured real output, backing this video's one quantified claim
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous build log of what resisted and what Claude contributed
