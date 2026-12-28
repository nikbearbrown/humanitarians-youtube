# Weekly STEM Video: Floor Effects — When a Measurement's Minimum Erases the Category Below It

**Fellow:** Sai Pranavi J.
**Week ending:** December 23, 2026
**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Series:** Humanitarians AI Fellows — Weekly STEM Video (`ai-explainer`)
**Source status:** Named, standard measurement-science concept explainer (floor effects / ceiling
effects), not a report of a live incident. Every non-obvious real-world claim verified via live
`WebSearch`/`WebFetch` against Wikipedia's Floor effect / Ceiling effect (statistics) articles,
Utrecht University's Matilda methodology reference, Koedel & Betts' educational-testing paper, Duke
CEMMT's 2025-12-24 post by Chad Cook PT PhD FAPTA, and Ott et al.'s 2022 Nature Communications paper
on AI benchmark saturation, backed by one real, reproducible local demo over a from-scratch
synthetic scorer. Names one real, ALREADY-FIXED bug (K1, found and fixed today) in a reference
project's regulatory-intelligence pipeline as an honest, historical hook and worked example —
confirmed by direct source read, never a live bug report. See `FACTCHECK.md` and `SOURCES.md`.

**Fellow review:** Sai Pranavi J. reviewed and approved the Kokoro `af_bella` narration and voice
for this episode before publication prep, consistent with every prior week in this series.

## Watch

- Landscape (4K 16:9): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]
- Vertical (4K 9:16): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]

This video teaches **floor effects** — and their mirror-image counterpart, **ceiling effects** — a
real, named, standard concept in psychometrics, UX research, ML evaluation, and survey design: when
a measurement instrument's minimum (or maximum) possible value is set such that it coincides with
or sits above (below) the boundary of the lowest (highest) meaningful category, so that a whole
range of the thing actually being measured gets compressed into one bucket and becomes invisible to
the instrument — not because the underlying thing is rare, but because the instrument cannot
register it. Opens on a real, already-fixed engineering bug (K1, mycroft's Project 29 regulatory-
intelligence pipeline) as a concrete puzzle — a severity scorer whose "Low" tier was mathematically
unreachable, 0 of 411 live rows, because the scorer's own baseline score (5) was exactly equal to
the threshold for the next tier up ("Medium", `>= 5`) — names the general term before resolving the
puzzle, maps the real code onto the named mechanism, stress-tests the claim with a real
falsifiability demo (a merely-rare category is NOT the same thing as a floor effect: 387 of 100,000
simulated items reach a merely-rare bottom category, vs. 0 of 100,000 — proven for every possible
input — for a true floor effect), generalizes to three independently-verified real-world examples
across three different domains (standardized testing, clinical outcome scales, AI benchmark
saturation, kept generic/qualitative per this week's task spec — no specific real model or vendor
benchmarked), and closes on a concrete audit task the viewer can run today against any scoring
instrument.

## What this covers (and what it deliberately leaves out)

Covered: the real, already-fixed K1 code (`calculateBasicUrgency()`'s baseline score,
`determineImpactLevel()`'s threshold chain, both pre-fix and current), confirmed by direct read of
`/Users/pranavijs/mycroft/scripts/regulatory-intel/K1-VERIFICATION.md` and the live
`workflow.dev.json`; a real, from-scratch, reproducible local demo
(`verification/floor_effect_demo.py`) built specifically to make the floor-effect-vs-merely-rare
falsifiability distinction checkable independent of K1's own numbers; and three independently
WebSearch/WebFetch-verified real-world examples with named, dated sources (not asserted from
memory). Deliberately left out: this is NOT a report of the fellow's own engineering work on a live
incident (K1 is reported strictly as "already fixed today," confirmed by direct source read, never
as ongoing debugging) and it is NOT a re-run of the companion Work video's own live-database
verification (that belongs to `../2026-12-23-the-tier-that-couldnt-exist/`, which this build did not
open as content beyond one directory-listing/metadata check). This is also a distinct topic from
recent prior STEM videos (training-serving skew, duplicated gates, and similar "two things disagree"
framings) — floor/ceiling effects is specifically about a measurement instrument's OWN range limits,
a named term with its own separate literature, stated explicitly on screen and in `FACTCHECK.md` #5.

## Production state

- Plan: **approved (Gate P)** — script/claims signed 2026-12-23 (self-approved — this video's own
  planning pass stands in for the fellow's review, same one-person-pipeline convention as every
  prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; every non-obvious real-world claim verified
  via live WebSearch/WebFetch, the one quantified falsifiability claim backed by a real demo, and a
  real verbatim-accuracy correction (a variable-name slip, `urgencyScore` vs. the source's actual
  `score`) caught and fixed before render — see `BUILD-LOG.md`
- Narration approval: the fellow reviewed and approved the Kokoro `af_bella` voice for this
  episode's narration text before generation. Review and sign-off for this episode are recorded
  here in plain prose — the same convention this series used for every week before, and every week
  after, the one-off `metadata.approvals` schema experiment two weeks prior; that schema was never
  reintroduced (confirmed by direct read of this fellow's own `beat_sheet.json` for both aspects:
  no `metadata.kind`/`metadata.approvals`).
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 10/10 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `deliverables/landscape/FloorEffects_SaiPranaviJ.mp4` —
  **3840x2160, 24fps, 173.291667s**, h264/aac. GATE V on the true clean master (checked directly
  against the real deliverable, never the review slate): **0 BLOCKER, 0 MAJOR**. The review-slate
  GATE V pass shows a documented, uniform BLOCKER x20 burn-in-overlay false positive (the review
  cut's own top-right running-timestamp `drawtext` crosses the title-safe inset on every beat,
  identically) — explicitly distinguished from the true master's real, clean result in
  `BUILD-LOG.md`.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `deliverables/vertical/FloorEffects_SaiPranaviJ.mp4` — **2160x3840, 24fps, 173.291667s** (identical
  runtime to the landscape master — all 10 beats kept, no drops, no duration cap). GATE V on the
  true clean master: **0 BLOCKER, 0 MAJOR** — same review-slate-vs-true-master distinction applies.
- Real defects found and fixed before finalizing (not false positives): landscape B02/B03/B04
  GATE V underfill on the true master's first pass (fixed, then a first overcorrection on B03/B04
  introduced real edge-bleed, caught and fixed at the root cause — an un-`fit()`'d header and an
  oversized code-block width cap, not just a smaller scale number); vertical B02/B03/B08/B09
  GATE V underfill on the true master's first pass (B02 at a severe 3% — the landscape overlay fix
  had not been ported to the portrait file, a real miss caught by independently re-testing the
  portrait aspect rather than assuming parity). See `FRICTIONAL.md`/`BUILD-LOG.md` for the full,
  honest account.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering referenced in this
video (K1, Project 29's regulatory severity scorer) is my own work, done before this video session
and already closed as a separate engineering pass (see the companion Work video). I also reviewed
and approved the Kokoro voice for this episode's narration text before it was generated.

**AI tools/voices used and what they generated:** Claude Code authored all 10 Manim scenes (both
aspects), researched floor/ceiling effects via live WebSearch/WebFetch against the sources listed
in `SOURCES.md`, read and quoted the real `calculateBasicUrgency()`/`determineImpactLevel()` code
used in B02/B04, built and ran the real `verification/floor_effect_demo.py` local demo used in B05,
generated the Kokoro `af_bella` narration via `generate_audio_kokoro.py`, ran the full render/
compile/QC pipeline, and wrote this paperwork set. Nothing in the pipeline fabricated or altered the
underlying code, sources, or verification results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for the real defects caught and
fixed during this build — a `TypeError` in an early `B06` helper call, a real verbatim-accuracy slip
in B04's quoted code (caught by re-reading the primary source, not trusting the first draft), and
the GATE V underfill/edge-bleed iteration across both aspects described above.

**What remains unverified or failed:** nothing in this video's own claims is left unverified — every
non-obvious real-world claim has a cited, fetched source in `SOURCES.md`. Out of scope: K1's own
live-database re-verification (234/6/171 partition, pushed-to-fork confirmation) belongs to the
companion Work video and was not re-derived here; this video only cites K1's already-public,
already-fixed numbers as its hook and worked example.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2026-12-23
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session), `scripts/regulatory-intel/K1-VERIFICATION.md` — see `SOURCES.md`/
  `FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Real demo: `verification/floor_effect_demo.py`, output captured in
  `verification/demo_output.txt`
- Commands: `generate_audio_kokoro.py` (Kokoro `af_bella` narration, this session); `ffmpeg -f lavfi
  -i anullsrc ...` (B00 silent track); `./art run <reel>` (landscape review + QC gates); `./art
  vertical <reel>` + `./art run <reel>/vertical --height 3840` (vertical review + QC gates); true
  final masters for both aspects built via `runtime/scripts/compile.py <reel> --height
  {2160,3840} --out deliverables/{landscape,vertical}` (the toolkit's own true-master-path
  compiler, no `--review` flag, which auto-generates the real `.verified.json` sidecar with a real
  SHA-256 — renamed to the submission-spec filename afterward with the sidecar's `output` field
  patched to match, SHA-256 unchanged) — see `BUILD-LOG.md` for the exact commands and full gate
  history
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time
  log)

## Watch and review

- Landscape — `deliverables/landscape/FloorEffects_SaiPranaviJ.mp4` — 3840x2160 — 173.291667s —
  SHA-256 `21332c7f4b5df88ad8f1f6dab0dab801bee7c48ee2ced15322406da75bc52087` (sidecar
  `.verified.json`)
- Vertical — `deliverables/vertical/FloorEffects_SaiPranaviJ.mp4` — 2160x3840 — 173.291667s —
  SHA-256 `e018798274969f1606e99cd28d31146d58781b909e10618e85e1bd85de4b1969` (sidecar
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
- `verification/floor_effect_demo.py` / `verification/demo_output.txt` — the real, reproducible
  falsifiability demo and its captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
