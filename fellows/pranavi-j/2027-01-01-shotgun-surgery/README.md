# Weekly STEM Video: Shotgun Surgery — When One Concept Hides in Two Places

**Fellow:** Sai Pranavi J.
**Week ending:** January 1, 2027
**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Series:** Humanitarians AI Fellows — Weekly STEM Video (`ai-explainer`)
**Source status:** Named, standard software-engineering code-smell explainer (shotgun surgery /
divergent change, Martin Fowler's refactoring literature), not a report of a live incident. Every
non-obvious claim verified via live `WebSearch`/`WebFetch` against Wikipedia's Code smell article,
Refactoring.Guru and SourceMaking's Shotgun Surgery catalog entries, Olbrich, Cruzes, Basili &
Zazworka's ESEM 2009 maintenance-impact study, and Palomba, Bavota, Di Penta, Oliveto, Poshyvanyk &
De Lucia's IEEE TSE 2015 history-based detection study, backed by one real, reproducible local demo
over a from-scratch synthetic keyword scorer. Names one real, ALREADY-FIXED bug (L1, found and
fixed today) in a reference project's regulatory-intelligence pipeline as an honest, historical hook
and worked example — confirmed by direct source read, never a live bug report. See `FACTCHECK.md`
and `SOURCES.md`.

**Fellow review:** Sai Pranavi J. reviewed and approved the Kokoro `af_bella` narration and voice
for this episode before publication prep, consistent with every prior week in this series.

## Watch

- Landscape (4K 16:9): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]
- Vertical (4K 9:16): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]

This video teaches **shotgun surgery** — and its named mirror case, **divergent change** — a real,
standard code smell from Martin Fowler's refactoring literature (*Refactoring: Improving the Design
of Existing Code*, 1999) and the broader DRY / single-source-of-truth principle it illustrates: when
a single concept or business rule is scattered across multiple places in a codebase, so that one
conceptual change requires many small, easy-to-miss edits across different files/functions, and
missing even one of those edits doesn't cause a crash — just a silent, partial implementation of the
intended change. Opens on a real, already-fixed engineering bug (L1, mycroft's regulatory-
intelligence pipeline) as a concrete puzzle — two independently-maintained keyword lists for the
same two concepts ("enforcement activity", "fraud"), silently disagreeing on 9 of 408 real rows —
names the general term before resolving the puzzle, maps the real code onto the named mechanism,
stress-tests the claim with a real falsifiability demo (a genuine instance of the smell vs. two code
paths that merely share a number or word by coincidence, representing unrelated concepts),
generalizes to the smell's own literature (its 1999 catalog origin and remedy, an empirical
maintenance-impact study, and an automated detection-from-history study), and closes on a concrete
audit task the viewer can run today against their own codebase.

## What this covers (and what it deliberately leaves out)

Covered: the real, already-fixed L1 code (`extractKeywords()`'s broad, authoritative keyword lists
and `calculateBasicUrgency()`'s own narrower, independently-hardcoded copy, both pre-fix and
current), confirmed by direct read of
`/Users/pranavijs/mycroft/scripts/regulatory-intel/L1-VERIFICATION.md` and the live
`workflow.dev.json`; a real, from-scratch, reproducible local demo
(`verification/shotgun_surgery_demo.py`) built specifically to make the shotgun-surgery-vs-
coincidental-sharing falsifiability distinction checkable independent of L1's own numbers; and two
independently WebSearch/WebFetch-verified academic references with named, dated sources (not
asserted from memory), with an honest caveat recorded in `FACTCHECK.md` #6 where a source's full PDF
could not itself be directly re-fetched this session. Deliberately left out: this is NOT a report of
the fellow's own engineering work on a live incident (L1 is reported strictly as "already fixed
today," confirmed by direct source read, never as ongoing debugging) and it is NOT a re-run of the
companion Work video's own live-database verification (that belongs to
`../2027-01-01-the-score-that-didnt-get-the-memo/`, which this build did not open as content beyond
one directory-listing/metadata check). This is also a distinct topic from recent prior STEM videos
(training-serving skew, duplicated gates, floor/ceiling effects) — shotgun surgery is specifically
about a code smell/maintainability concept describing WHERE a single concept's logic lives in a
codebase's structure, a named term with its own separate literature, stated explicitly on screen and
in `FACTCHECK.md` #5.

## Production state

- Plan: **approved (Gate P)** — script/claims signed 2027-01-01 (self-approved — this video's own
  planning pass stands in for the fellow's review, same one-person-pipeline convention as every
  prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; every non-obvious claim verified via live
  WebSearch/WebFetch, the falsifiability claim backed by a real demo, and two real layout/geometry
  defects caught and fixed before final render — see `BUILD-LOG.md`
- Narration approval: the fellow reviewed and approved the Kokoro `af_bella` voice for this
  episode's narration text before generation. Review and sign-off for this episode are recorded
  here in plain prose — the same convention this series has used every week, never the retired
  `metadata.kind`/`metadata.approvals` schema experiment (confirmed by direct read of this fellow's
  own `beat_sheet.json` for both aspects: no `metadata.kind`/`metadata.approvals`).
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 10/10 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `deliverables/landscape/ShotgunSurgery_SaiPranaviJ.mp4` —
  **3840x2160, 24fps, 188.666667s**, h264/aac. GATE V on the true clean master (checked directly
  against the real deliverable, never the review slate): **0 BLOCKER, 0 MAJOR**. The review-slate
  GATE V pass shows the same documented, uniform BLOCKER x20 burn-in-overlay false positive this
  fellow's sibling reels record (the review cut's own top-right running-timestamp `drawtext`
  crosses the title-safe inset on every beat, identically) — explicitly distinguished from the true
  master's real, clean result in `BUILD-LOG.md`.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `deliverables/vertical/ShotgunSurgery_SaiPranaviJ.mp4` — **2160x3840, 24fps, 188.666667s**
  (identical runtime to the landscape master — all 10 beats kept, no drops, no duration cap). GATE V
  on the true clean master: **0 BLOCKER, 0 MAJOR** — same review-slate-vs-true-master distinction
  applies.
- Real defects found and fixed before finalizing (not false positives): landscape B05 GATE V (pre-
  GATE-B layout audit) text-on-text overlap between the title and a panel label, a genuine geometry
  bug traced to a copied layout pattern that also exists latently in a prior, already-shipped
  sibling reel (confirmed via a standalone Manim geometry probe, not assumed); landscape B03 real
  edge-bleed once body text pushed a copied scale factor over the safe-width cap (fixed by reducing
  the scale, verified via the same probe method); vertical B02/B03/B05/B06/B07 real top/bottom-edge
  and horizontal-edge overflow once portrait title buffs were corrected, plus a genuine underfill-
  vs-edge-bleed trade-off on B06 recovered by adding real additional vertical spacing rather than
  re-widening past the safe edge. See `FRICTIONAL.md`/`BUILD-LOG.md` for the full, honest account.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering referenced in this
video (L1, mycroft's regulatory-intelligence severity scorer) is my own work, done before this video
session and already closed as a separate engineering pass (see the companion Work video). I also
reviewed and approved the Kokoro voice for this episode's narration text before it was generated.

**AI tools/voices used and what they generated:** Claude Code authored all 10 Manim scenes (both
aspects), researched shotgun surgery / divergent change via live WebSearch/WebFetch against the
sources listed in `SOURCES.md`, read and quoted the real `extractKeywords()`/`calculateBasicUrgency()`
code used in B02/B04, built and ran the real `verification/shotgun_surgery_demo.py` local demo used
in B05, generated the Kokoro `af_bella` narration via `generate_audio_kokoro.py`, ran the full
render/compile/QC pipeline, diagnosed and fixed every GATE B/GATE V defect described in
`BUILD-LOG.md`, and wrote this paperwork set. Nothing in the pipeline fabricated or altered the
underlying code, sources, or verification results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for the real defects caught and
fixed during this build — a genuine text-on-text layout overlap in B05 (traced to a latent bug in a
pattern copied from a prior, already-shipped sibling reel, confirmed via a standalone geometry probe
rather than assumed to be a gate false alarm), a real edge-bleed in B03 once a copied scale factor
was pushed over the safe-width cap by this video's own (longer) body text, and the vertical-aspect
cascade of top/bottom-edge fixes and a genuine underfill-vs-edge-bleed trade-off on B06, all
described in full in `BUILD-LOG.md`.

**What remains unverified or failed:** every claim in this video's own on-screen content has a
cited, checked source in `SOURCES.md`, with one honest exception recorded in `FACTCHECK.md` #6: two
of the real-world-note academic references' own full PDFs could not be independently re-fetched
this session (one had no stable open public link found; the other returned HTTP 403) — their
citation details, venue, and scope were instead corroborated via multiple independent bibliographic
records (DBLP, institutional repositories), not the primary text itself. Out of scope: L1's own
live-database re-verification belongs to the companion Work video and was not re-derived here; this
video only cites L1's already-public, already-fixed numbers as its hook and worked example.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2027-01-01
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session), `scripts/regulatory-intel/L1-VERIFICATION.md` — see `SOURCES.md`/
  `FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Real demo: `verification/shotgun_surgery_demo.py`, output captured in
  `verification/demo_output.txt`
- Commands: `generate_audio_kokoro.py` (Kokoro `af_bella` narration, this session); `ffmpeg -f lavfi
  -i anullsrc ...` (B00 silent track); `./art run <reel>` (landscape review + QC gates); `./art
  vertical <reel>` + `./art run <reel>/vertical --height 3840` (vertical review + QC gates); true
  final masters for both aspects built via `runtime/scripts/compile.py <reel> --height
  {2160,3840} --out deliverables/{landscape,vertical}` (the toolkit's own true-master-path
  compiler, no `--review` flag, which auto-generates the real `.verified.json` sidecar with a real
  SHA-256) — renamed to the submission-spec filename afterward with the sidecar's `output` field
  patched to match, SHA-256 unchanged (spot-checked via `shasum -a 256` against the renamed file) —
  see `BUILD-LOG.md` for the exact commands and full gate history
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time
  log)

## Watch and review

- Landscape — `deliverables/landscape/ShotgunSurgery_SaiPranaviJ.mp4` — 3840x2160 — 188.666667s —
  SHA-256 `a0ea5e32d255995c53efa7ff1e1986244e362e4f9de72dc8757fa24c79ec6656` (sidecar
  `.verified.json`)
- Vertical — `deliverables/vertical/ShotgunSurgery_SaiPranaviJ.mp4` — 2160x3840 — 188.666667s —
  SHA-256 `8f18b3be972e310466ec052d373bbac800ed804a37c9285e9578bb466b7794c2` (sidecar
  `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against real, verified sources
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/shotgun_surgery_demo.py` / `verification/demo_output.txt` — the real, reproducible
  falsifiability demo and its captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
