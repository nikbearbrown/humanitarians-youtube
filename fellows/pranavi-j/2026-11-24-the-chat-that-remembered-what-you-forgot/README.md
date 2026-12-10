# Weekly Work Report: The Chat That Remembered What You Forgot

**Fellow:** Sai Pranavi J.
**Week ending:** November 24, 2026
**Project:** Project 29 — Financial Regulatory Intelligence System (`mycroft` repo,
`Regulatory_QA/backend/app/rag.py`'s `RegulatoryRAG.build_vectorstore()`)
**Source status:** Real engineering work. Every claim traces to this week's G1 fix (closed
2026-11-24, commit `ae470ff` on `feature/regulatory-intelligence-hardening`) and this session's own
live Python/chromadb/langchain verification harness (`verification/verify_vectorstore_leak.py`) —
run against the real, installed `chromadb` + `langchain-community`/`langchain-core` packages in an
isolated venv.

## Watch

- Landscape (4K 16:9): [Drive folder](https://drive.google.com/drive/folders/1FekLe0R_V5S_4COyKirxWSYcQV31v3-K)
- Vertical (4K 9:16): [Drive folder](https://drive.google.com/drive/folders/110H2q2Ik9a4juNAl2kwPaqAWjIj7a0A5)

This video covers a bug found and fixed this week (G1) in Project 29's regulatory intelligence
chat backend. D1 (2026-11-03) and F1 (2026-11-19) both fixed the dashboard's severity-stats query;
G1 is a different root cause in a different component entirely: `rag.py`'s `RegulatoryRAG` is a
module-level singleton (`_rag_engine`), reused across every `POST /api/chat` request
(`routers/chat.py`'s `ask_question()`). Each request calls `build_vectorstore(feeds)`, which
rebuilds the vectorstore from only the currently-selected feeds via `Chroma.from_documents(...,
collection_name="regulatory_feeds", persist_directory=None)`. `persist_directory=None` strongly
implies each call gets an isolated, fresh in-memory store — it doesn't. `langchain_community
.vectorstores.Chroma.__init__` builds a `chromadb.Client(chromadb.config.Settings())` with no
client passed; chromadb's `SharedSystemClient` caches the underlying ephemeral system by a
settings-derived key, so every "fresh" client constructed in the same process resolves to the SAME
underlying in-memory store. New documents get fresh random UUIDs (no `ids=` passed) — never
replacing anything — so every prior call's documents stay in the collection indefinitely, for the
life of the backend process. A completely ordinary multi-turn chat session triggers it: select
feeds A, ask a question, then deselect A, select unrelated feeds B, ask a second question. B's
`similarity_search` now searches a collection containing BOTH A's and B's documents — a user can
get an answer "about" their newly-selected feeds that's actually quoting content from feeds they
explicitly deselected in a prior turn. The fix deletes the stale `"regulatory_feeds"` collection
before each rebuild, guarded on `self.vectorstore is not None` so the first call is unaffected.

## What this covers (and what it deliberately leaves out)

Covered: the real singleton pattern (`_rag_engine`/`get_rag_engine()`), the real pre-fix
`build_vectorstore()` rebuild call with `persist_directory=None`, and the chromadb
`SharedSystemClient`-caching mechanism that makes it misleading, all shown verbatim; the real
`routers/chat.py` `ask_question()` call sequence; the exact two-line diff that adds the
`delete_collection` guard, and what was deliberately left untouched (`create_documents()`/
chunking/embeddings, `query()`'s prompt construction and Ollama call, E1's 10-feed cap, D1/F1's
dashboard severity queries); and the real before/after results from a live Python/chromadb/
langchain harness built and run this session against the real, installed libraries in an isolated
venv (pre-fix: turn-2 collection count 2, not reset, with a reproduced Feed-A-document leak into
the Feed-B-only turn's `similarity_search`; post-fix: count correctly resets to 1, no leak) — 8/8
assertions pass, matching `G1-VERIFICATION.md`'s own reported pre-fix/post-fix narrative exactly.
Two honest items at full weight: this was verified by reproducing the fix's exact logic in an
isolated harness, not by running the live FastAPI backend over real HTTP (no server process was up
this session), and `source_distribution`'s own 30-day staleness window (flagged when F1 closed)
remains open and unaddressed.

Deliberately left out: no claim that this bug was observed to corrupt a real user's live chat
session in production — this closes a confirmed, reproducible defect, verified against the real
chromadb/langchain libraries, not an observed end-user incident. The Feed A / Feed B content used
in this session's own verification harness is synthetic demonstration content, never presented as
real regulatory-feed data — this is an in-process state bug, not DB-rooted, per
`G1-VERIFICATION.md`'s own framing, so no live-DB query or real feed content was needed or shown.

## Production state

- Plan: **approved (Gate P)** — signed 2026-11-24
- Fact-check gate: **resolved** — see `FACTCHECK.md`; both honest limits kept at full weight, no
  softening
- Narration approval: **approved** — Kokoro `af_bella`, locked 2026-11-24
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 9/9 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `LeakyVectorStore_SaiPranaviJ.mp4`, **3840x2160, 24fps,
  172.791667s**, h264/aac. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `LeakyVectorStore_SaiPranaviJ.mp4`, **2160x3840, 24fps, 172.791667s** (identical duration to the
  landscape master — all 9 beats kept, no drops, no duration cap). GATE V on the true clean master:
  **0 BLOCKER, 0 MAJOR**.
- Personally re-verified (not just trusting the build report): extracted and viewed real frames
  from both final deliverables — B00's title card, B03's singleton/call-sequence panels with the
  real verbatim code, B04's real diff, B05's real live-harness table, B08's sign-off — in both
  aspects. "Sai Pranavi J." and "@HumanitariansAI" confirmed correct everywhere they appear. Two
  post-build self-reviews caught and fixed real defects before finalizing: a verbatim-accuracy
  check caught 2 code-quote inaccuracies in B03 against the real `rag.py`, and a house-style audit
  caught gold used as a text color in 4 beats (house rule: gold is fill/stroke-only) — see
  `FRICTIONAL.md`/`BUILD-LOG.md`. Both true masters were rebuilt and re-confirmed GATE V clean after
  each fix.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering (finding the
shared-singleton/`SharedSystemClient` leak, confirming it against the real chromadb/langchain
classes, the fix itself, and closing it this week as G1) is my own work on Project 29, done before
this video session.

**AI tools/voices used and what they generated:** Claude Code authored all 9 Manim scenes (both
aspects), built and ran the live Python/chromadb/langchain verification harness used in B05
(reproducing `build_vectorstore()`'s exact pre-fix and post-fix bodies against two simulated chat
turns with disjoint feed sets, in an isolated venv with the real installed libraries), generated
the Kokoro `af_bella` narration audio, ran the full render/compile/QC pipeline, and wrote this
paperwork set. Nothing in the pipeline fabricated or altered the underlying code or verification
results.

**What I rejected or corrected:** none — the beat sheet and fact-check were already approved before
the build began; the build work focused on authoring the visuals accurately against the approved
claims and fixing any real layout/timing defects caught by GATE A/B/V (documented in
`BUILD-LOG.md` and, contemporaneously, in `FRICTIONAL.md`).

**What remains unverified or failed:** this session's harness reproduces `build_vectorstore()`'s
exact patched logic in an isolated environment using the real underlying libraries — it does not
load the live FastAPI app or make a real HTTP request, matching `RUN_LOG.md`'s own stated
limitation (no server process was up this session). `source_distribution`'s own 30-day staleness
window has the same structural risk as the one fixed in F1, per `RUN_LOG.md`'s own "Open issues"
line — flagged in B06 at full weight, not smoothed over. Both final masters are GATE V clean and
personally frame-checked (see `BUILD-LOG.md`).

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2026-11-24
- Source: `mycroft` repo, `Regulatory_QA/backend/app/rag.py` (read-only — not modified by this
  video session; the fix is already committed as `ae470ff`),
  `Regulatory_QA/backend/app/routers/chat.py`, `scripts/regulatory-intel/G1-VERIFICATION.md`,
  `logs/RUN_LOG.md`'s 2026-11-24 entry — see `SOURCES.md`/`FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Live verification: `verification/verify_vectorstore_leak.py` (run via an isolated venv with the
  real `chromadb`/`langchain-community`/`langchain-core` packages — not installed in the main
  environment), captured in `verification/verify_vectorstore_leak_output.txt`
- Commands: `python3 brutalist/runtime/scripts/generate_audio_kokoro.py <reel>` (Kokoro TTS),
  `ffmpeg -f lavfi -i anullsrc ...` (B00 silent track), `./art run <reel>` (landscape review + QC
  gates), the toolkit's documented manual-true-master workaround
  (`ffmpeg -f concat -safe 0 -i clips/concat.txt -i clips/_work/master.wav ...` — `./art final`'s
  own embedded GATE V has no `--lenient` escape hatch and refuses on any MAJOR finding),
  `./art vertical <reel>` + `./art run <reel>/vertical` (vertical review + QC gates),
  `final_frame_check.py --lenient` (standalone GATE V re-check on both true finals, run from inside
  the reel folder directly)
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time
  log)

## Watch and review

- Landscape — `deliverables/landscape/LeakyVectorStore_SaiPranaviJ.mp4` — 3840x2160 —
  172.791667s — SHA-256 `4c18df456e8c15b863c1c83ccca9db67c93e2e58971c7908d000578521ccc51f`
  (sidecar `.verified.json`)
- Vertical — `deliverables/vertical/LeakyVectorStore_SaiPranaviJ.mp4` — 2160x3840 —
  172.791667s — SHA-256 `93b82967c144fd2ad5a7114447b948d95771ce6753c001809e297134bf742c17`
  (sidecar `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against the real `rag.py`/`routers/chat.py` code and this
  session's own live-harness verification
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/verify_vectorstore_leak.py` / `verification/verify_vectorstore_leak_output.txt` —
  the live Python/chromadb/langchain harness and its captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
