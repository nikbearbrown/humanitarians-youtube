# Weekly Work Report: The Score That Didn't Get the Memo

**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Fellow:** Sai Pranavi J.
**Week ending:** January 1, 2027
**Project:** Project 29 — Financial Regulatory Intelligence System (`mycroft` repo,
`scripts/regulatory-intel/workflow.dev.json`'s `Keyword Analysis & Urgency Scoring` n8n node)
**Source status:** Real engineering work. Every claim traces to this week's L1 fix (committed on top
of last week's K1, commit `d80ad57` on `feature/regulatory-intelligence-hardening`) and this
session's own independent re-derivation: a direct read of the real, current `workflow.dev.json`, and
a from-scratch re-derivation of enforcement/fraud keyword matches and urgency scores from the real
stored `title`/`content` text for all 411 live rows (not a re-aggregation of the already-stored
numeric columns). **L1 is committed AND pushed to the fork remote**
(`github.com/SaiPranaviJeedigunta/mycroft`), confirmed this session via `git fetch fork` — there is
no "not yet pushed" caveat.

## Watch

- Landscape (4K 16:9): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]
- Vertical (4K 9:16): [pending Drive upload — this session doesn't have upload access; links added
  after the fellow uploads]

This video covers a bug found and fixed this week (L1) in Project 29's regulatory intelligence
pipeline, on top of last week's K1 fix in the same `Keyword Analysis & Urgency Scoring` node.
`extractKeywords()` and `calculateBasicUrgency()` each maintained their own, independently-written
keyword list for the same two concepts — enforcement and fraud. The broader list (`extractKeywords`)
sets `is_enforcement` and the `fraud` category flag, the columns every other part of the system
already treats as authoritative; but `calculateBasicUrgency`'s own separate, narrower, hard-coded
list was all that moved the displayed `urgency_score`. An item matched only via a broader-list-only
word (`violation`, `sanctioned`, `charged`, `settled` for enforcement; `misrepresentation`, `ponzi`,
`insider trading`, `scheme` for fraud) got correctly flagged, but its displayed score never reflected
it. The fix makes `calculateBasicUrgency` reuse the exact `keywordMatches` object `extractKeywords`
already computed, instead of re-testing its own separate list — one source of truth, structurally
unable to diverge again.

## What this covers (and what it deliberately leaves out)

Covered: the real `Keyword Analysis & Urgency Scoring` node's `jsCode`, both pre-fix (`git show
4bd9a74:scripts/regulatory-intel/workflow.dev.json`) and post-fix (current, `d80ad57`, on disk); the
exact diff (`git diff 4bd9a74 d80ad57`, touching only `calculateBasicUrgency`'s signature, its two
enforcement/fraud conditionals, and the one call site, plus K1's already-landed Medium threshold);
and this session's own independently re-derived figures against the real `mycroft_intelligence`
database, matching `L1-VERIFICATION.md`'s own reported figures exactly on every count: 411 total
rows, 3 non-reproducible hand-seeded fixture rows (ids 2, 3, 4), 408 reproducible rows, 9 rows with a
corrected `urgency_score` (ids 112, 153, 338, 347, 483, 555, 1008, 1028, 1093), 0 `impact_level`
reclassifications. Two honest items at full weight: everything downstream of `urgency_score`/
`impact_level` (`determineImpactLevel`'s own thresholds from K1, `extractKeywords()` itself, the 4
purely informational categories, and every downstream consumer) is untouched; and the 3 hand-seeded
fixture rows are left exactly as stored — disclosed for visibility, not corrected, since no version
of this function can derive them from their real content.

Deliberately left out: no claim that this defect was observed to mislead a real operator in
production — this closes a confirmed, reproducible drift between two keyword lists, verified by
independently re-deriving the comparison from real stored text this session, not an observed
incident. No row titles are shown in this video — only aggregate counts and code, matching this
series' established convention.

## Production state

- Plan: **approved (Gate P)** — script/claims signed 2027-01-01 (self-approved — this video's own
  planning pass stands in for the fellow's review, same one-person-pipeline convention as every
  prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; both honest limits kept at full weight, no
  softening
- Narration approval: **approved** — the fellow reviewed and approved the Kokoro `af_bella` voice
  for this episode's narration text 2027-01-01, before generation. Review and sign-off for this
  episode are recorded here in plain prose, the same convention this series used for every week
  before the one-off `metadata.approvals` schema experiment two weeks prior — that schema was retired
  the following week and has not been reintroduced (see the 2026-12-15 Work video's README).
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 9/9 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `ScoreMemo_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  181.333333s**, h264/aac. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `ScoreMemo_SaiPranaviJ.mp4` — **2160x3840, 24fps, 181.333333s** (identical runtime to the
  landscape master — all 9 beats kept, no drops, no duration cap). GATE V on the true clean master:
  **0 BLOCKER, 0 MAJOR**.
- Personally re-verified (not just trusting the build report): reviewed both real contact sheets and
  a directly extracted B08 frame from both final deliverables — B02's two keyword-list panels with
  missing-word counts flagged, B05's 411/3/408/9/0 re-derivation table (with the "pushed to the fork
  remote — no caveat" line, matching this session's own re-derivation output exactly), and both
  honest-limit/takeaway cards — in the landscape master, plus the full vertical contact sheet. "Sai
  Pranavi J." and "@HumanitariansAI" confirmed correct everywhere they appear, both aspects. Real
  defects were found and fixed before finalizing (not false positives): landscape B02 underfill then
  an overcorrected edge-bleed (true master, first and second pass), and vertical B03 outside-safe-area
  plus a B04 fully-off-frame footnote (both caught by GATE B before any master was ever built) — see
  `FRICTIONAL.md`/`BUILD-LOG.md`. A separate real pipeline bug was also found and fixed in this
  session's own build process (not the video's subject): a frame-boundary/retime-direction rounding
  defect in the toolkit's own `compile.py` that silently dropped one video frame on 4 of 9 beats,
  diagnosed from first principles and fixed with a small render-safety buffer — see `BUILD-LOG.md`.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.
  `mycroft` commit `d80ad57` IS already pushed to the fork remote — stated accurately, not left as an
  open item.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering (recognizing that
`calculateBasicUrgency`'s own scoring check was narrower than the `extractKeywords`-derived flags
everything else already trusted, confirming the drift live against the database, the fix itself, and
closing it today as L1, on top of last week's K1) is my own work on Project 29, done before this
video session. I also reviewed and approved the Kokoro voice for this episode's narration text before
it was generated.

**AI tools/voices used and what they generated:** Claude Code authored all 9 Manim scenes (both
aspects), independently re-derived the enforcement/fraud matches and urgency scores from the real
stored text used in B02/B03/B05 (via live `psql` plus a from-scratch Python re-implementation of both
function versions, not a copy of already-stored numeric columns), read and quoted the real `Keyword
Analysis & Urgency Scoring` `jsCode` used in B03/B04, confirmed via `git fetch fork` that commit
`d80ad57` is live on the fork remote, generated the Kokoro `af_bella` narration via
`generate_audio_kokoro.py`, ran the full render/compile/QC pipeline, diagnosed and fixed a real
frame-rounding defect in the render pipeline itself, and wrote this paperwork set. Nothing in the
pipeline fabricated or altered the underlying workflow, code, or verification results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for the real layout/timing
defects caught and fixed during this build: a frame-boundary/retime-direction rounding bug in
`compile.py` affecting 4 of 9 beats' clip durations (diagnosed from first principles, fixed with a
render-safety buffer, applied proactively to both aspects); landscape `B02_TwoListsOneFlag` underfill
then an overcorrected edge-bleed (two real, sequential defects, not one); and vertical
`B03_TwoSourcesOfTruth`'s outside-safe-area title/zinger plus `B04_OneSourceOfTruth`'s fully
off-frame footnote (both caught by GATE B's pre-render layout audit, before any clip was even
compiled). A separate, non-reproducing transient build hiccup was investigated directly rather than
blindly retried or ignored.

**What remains unverified or failed:** `determineImpactLevel`'s thresholds (K1, already closed last
week), `extractKeywords()` itself, the 4 purely informational categories (compliance/crypto/
securities/derivatives), and every downstream consumer of `impact_level`/`urgency_score` were not
re-evaluated or re-tested this session — they're explicitly out of scope for L1. The 3 hand-seeded
fixture rows (ids 2, 3, 4) remain exactly as stored, not correctable by any version of this function
from their real content — disclosed, not fixed. See `FACTCHECK.md`/`BUILD-LOG.md`.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2027-01-01
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session; the fix is already committed and pushed, `d80ad57`),
  `scripts/regulatory-intel/L1-VERIFICATION.md` — see `SOURCES.md`/`FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Live verification: this session's own `psql` queries plus a Python re-derivation against
  `localhost:5431/mycroft_intelligence` (read-only, `SELECT`-only), captured in
  `verification/l1_verification_output.txt`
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

- Landscape — `deliverables/landscape/ScoreMemo_SaiPranaviJ.mp4` — 3840x2160 —
  181.333333s — SHA-256 `80fef6669fa90012ef142e9b5dbbdd02fcbd577db5a90b7a7c46d9a245b9c563`
  (sidecar `.verified.json`)
- Vertical — `deliverables/vertical/ScoreMemo_SaiPranaviJ.mp4` — 2160x3840 —
  181.333333s — SHA-256 `6187396db82f2ce05942ea3a223ee7448f9ec50d1a36d842cebd337bb8411dac`
  (sidecar `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against the real `workflow.dev.json` (`Keyword Analysis &
  Urgency Scoring` node) and this session's own live-DB re-derivation
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/l1_verification_output.txt` — this session's own live `psql`/Python re-derivation and
  its captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
