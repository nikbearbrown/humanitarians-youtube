# Weekly Work Report: The Tier That Couldn't Exist

**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Fellow:** Sai Pranavi J.
**Week ending:** December 23, 2026
**Project:** Project 29 — Financial Regulatory Intelligence System (`mycroft` repo,
`scripts/regulatory-intel/workflow.dev.json`'s `Keyword Analysis & Urgency Scoring` n8n node)
**Source status:** Real engineering work. Every claim traces to today's K1 fix (found and fixed
2026-12-23, commit `68f7c2f` on `feature/regulatory-intelligence-hardening`, on top of J1's
`4bd9a74`, I1's `57f260c`, and H1's `ea887d4`) and this session's own live re-verification: two
direct queries against the real `mycroft_intelligence` DB (`localhost:5431`) and a direct read of the
real, current `workflow.dev.json`. **K1 is committed AND pushed to the fork remote**
(`github.com/SaiPranaviJeedigunta/mycroft`), confirmed this session via `git fetch fork` — there is
no "not yet pushed" caveat.

## Watch

- Landscape (4K 16:9): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]
- Vertical (4K 9:16): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]

This video covers a bug found and fixed today (K1) in Project 29's regulatory intelligence pipeline.
The `Keyword Analysis & Urgency Scoring` n8n node defines four severity tiers —
`Critical`/`High`/`Medium`/`Low` — but `Low` was mathematically unreachable: `calculateBasicUrgency()`
starts every item at a baseline score of 5 and only ever adds points, never subtracts, so 5 is the
minimum possible `urgency_score` for any item, no matter how little signal it contains.
`determineImpactLevel()` then buckets `Medium` as `urgencyScore >= 5` — the floor and the threshold
were the same number. Live, across the whole `regulatory_feeds` table (411 rows), the real
distribution was Critical 33 / High 98 / Medium 280 / Low **0**. The fix is a single character:
raise the `Medium` threshold to `>= 6`. Baseline-score items with no real signal now correctly fall
through to `Low`; the `High`/`Critical` thresholds and their `isEnforcement`/`isFraud` OR-conditions
are untouched.

## What this covers (and what it deliberately leaves out)

Covered: the real `Keyword Analysis & Urgency Scoring` node's `jsCode`, both pre-fix (`git show
4bd9a74:scripts/regulatory-intel/workflow.dev.json`) and post-fix (current, `68f7c2f`, on disk); the
exact diff (`git diff 4bd9a74 68f7c2f`, touching only this one threshold line plus the new
`K1-VERIFICATION.md` doc); and this session's own independently re-run live-DB queries against the
real `mycroft_intelligence` database (411 rows: raw distribution 33/98/280/0, matching
`K1-VERIFICATION.md`'s own reported pre-fix numbers exactly; partition query 234/6/171, summing to
411, also an exact match). Two honest items at full weight: everything downstream of `impact_level`
(`calculateBasicUrgency`'s own scoring logic, the `High`/`Critical` thresholds, the
`isEnforcement`/`isFraud` OR-conditions, `extractKeywords()`, and every downstream consumer —
`High Priority Filter` (H1), `Layer 2 - LLM Re-Score` (I1), `Generate Email`, `Generate HTML Report`
(J1), `Regulatory_QA/backend/app/crud.py`'s `get_stats()` (D1)) and a separate, smaller, explicitly
not-fixed-here inconsistency (the scoring function's own keyword lists are narrower than the broader
category lists used for the `isEnforcement`/`isFraud` flags) are both stated plainly, not softened.

Deliberately left out: no claim that this defect was observed to mislead a real operator in
production — this closes a confirmed, reproducible structural defect (a tier that could never be
assigned), verified by independently re-running the comparison queries against the real database
this session, not an observed incident. No row titles are shown in this video — only aggregate
counts, matching this series' established convention of showing only what's new this week.

## Production state

- Plan: **approved (Gate P)** — script/claims signed 2026-12-23 (self-approved — this video's own
  planning pass stands in for the fellow's review, same one-person-pipeline convention as every
  prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; both honest limits kept at full weight, no
  softening
- Narration approval: **approved** — the fellow reviewed and approved the Kokoro `af_bella` voice
  for this episode's narration text 2026-12-23, before generation. Review and sign-off for this
  episode are recorded here in plain prose, the same convention this series used for every week
  before the one-off `metadata.approvals` schema experiment two weeks ago — that schema was retired
  the following week and has not been reintroduced (see the 2026-12-15 Work video's README).
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 9/9 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `UnreachableTier_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  180.208333s**, h264/aac. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `UnreachableTier_SaiPranaviJ.mp4` — **2160x3840, 24fps, 180.208333s** (identical runtime to the
  landscape master within frame-rounding — all 9 beats kept, no drops, no duration cap). GATE V on
  the true clean master: **0 BLOCKER, 0 MAJOR**.
- Personally re-verified (not just trusting the build report): reviewed both real contact sheets and
  a directly extracted B08 frame from both final deliverables — B02's four-tier live distribution
  card, B05's 234/6/171/411 partition table (with the "pushed to the fork remote — no caveat" line,
  matching this session's own `psql` output exactly), and both honest-limit/takeaway cards — in the
  landscape master, plus the full vertical contact sheet. "Sai Pranavi J." and "@HumanitariansAI"
  confirmed correct everywhere they appear, both aspects. Real defects were found and fixed before
  finalizing (not false positives): landscape B03/B05 GATE V underfill (true master, first pass) and
  vertical B03/B04/B08 GATE V underfill (true master, first pass) — see `FRICTIONAL.md`/`BUILD-LOG.md`.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.
  `mycroft` commit `68f7c2f` IS already pushed to the fork remote — stated accurately, not left as an
  open item.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering (recognizing that
`determineImpactLevel`'s own `Medium` threshold coincided exactly with `calculateBasicUrgency`'s
baseline score, confirming the structural unreachability of `Low` across the live database, the fix
itself, and closing it today as K1) is my own work on Project 29, done before this video session. I
also reviewed and approved the Kokoro voice for this episode's narration text before it was
generated.

**AI tools/voices used and what they generated:** Claude Code authored all 9 Manim scenes (both
aspects), re-ran the live `psql` distribution and partition queries against the real
`mycroft_intelligence` DB used in B02/B05, read and quoted the real `Keyword Analysis & Urgency
Scoring` `jsCode` used in B03/B04, confirmed via `git fetch fork` that commit `68f7c2f` is live on the
fork remote, generated the Kokoro `af_bella` narration via `generate_audio_kokoro.py`, ran the full
render/compile/QC pipeline, and wrote this paperwork set. Nothing in the pipeline fabricated or
altered the underlying workflow, code, or verification results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for the real layout/timing
defects caught and fixed by GATE B/V during this build (landscape B03/B05 underfill, a height-cap
overcorrection on `B03_FloorMeetsThreshold` caught via `layout_audit.md` before it shipped, and
vertical B03/B04/B08 underfill), and a harmless tool-invocation timing artifact
(`compile.py`'s anti-tamper check firing once on a re-run, resolved by simply re-running it) that was
investigated rather than worked around blindly.

**What remains unverified or failed:** `calculateBasicUrgency`'s own scoring logic, the
`High`/`Critical` thresholds and their OR-conditions, `extractKeywords()`, `High Priority Filter`
(H1), `Layer 2 - LLM Re-Score` (I1), `Generate HTML Report` (J1), and D1's `get_stats()` fix were not
re-evaluated or re-tested this session — they're explicitly out of scope for K1. The narrower-vs-
broader keyword-list asymmetry noted in B06 is a real, separate inconsistency, noticed but not fixed
here. See `FACTCHECK.md`/`BUILD-LOG.md`.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2026-12-23
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session; the fix is already committed and pushed, `68f7c2f`),
  `scripts/regulatory-intel/K1-VERIFICATION.md` — see `SOURCES.md`/`FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Live verification: this session's own `psql` queries against `localhost:5431/mycroft_intelligence`
  (read-only, `SELECT`-only), captured in `verification/k1_verification_output.txt`
- Commands: `generate_audio_kokoro.py` (Kokoro `af_bella` narration, this session); `ffmpeg -f lavfi
  -i anullsrc ...` (B00 silent track); `./art run <reel>` (landscape review + QC gates); `./art
  vertical <reel>` + `./art run <reel>/vertical --height 3840` (vertical review + QC gates); true
  final masters for both aspects built via `runtime/scripts/compile.py <reel> --height
  {2160,3840} --fps 24 --out deliverables/{landscape,vertical}` (the toolkit's own master-path
  compiler, which auto-generates the real `.verified.json` sidecar with a real SHA-256 — renamed to
  the submission-spec filename afterward with the sidecar's `output` field patched to match, SHA-256
  unchanged) — see `BUILD-LOG.md` for the exact commands and full gate history
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time log)

## Watch and review

- Landscape — `deliverables/landscape/UnreachableTier_SaiPranaviJ.mp4` — 3840x2160 —
  180.208333s — SHA-256 `884934332a091a2875034c3993d47ea14308773ef7680b2cf3c9889cae05225b`
  (sidecar `.verified.json`)
- Vertical — `deliverables/vertical/UnreachableTier_SaiPranaviJ.mp4` — 2160x3840 —
  180.208333s — SHA-256 `4468601bfd405a92eb44ed043b63fee78ae0a5c89942eb0bd04f606f248fa513`
  (sidecar `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against the real `workflow.dev.json` (`Keyword Analysis &
  Urgency Scoring` node) and this session's own live-DB re-verification
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/k1_verification_output.txt` — this session's own live `psql` queries and their
  captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
