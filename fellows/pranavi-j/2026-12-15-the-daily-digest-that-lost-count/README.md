# Weekly Work Report: The Daily Digest That Lost Count

**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Fellow:** Sai Pranavi J.
**Week ending:** December 15, 2026
**Project:** Project 29 — Financial Regulatory Intelligence System (`mycroft` repo,
`scripts/regulatory-intel/workflow.dev.json`'s `Generate HTML Report` n8n node)
**Source status:** Real engineering work. Every claim traces to today's J1 fix (found and fixed
2026-12-15, commit `4bd9a74` on `feature/regulatory-intelligence-hardening`, on top of I1's
`57f260c` and H1's `ea887d4`) and this session's own live re-verification: a direct query against
the real `mycroft_intelligence` DB (`localhost:5431`) and a direct read of the real, current
`workflow.dev.json`. **J1 is committed AND pushed to the fork remote**
(`github.com/SaiPranaviJeedigunta/mycroft`), confirmed this session via `git fetch fork` — there is
no "not yet pushed" caveat.

## Watch

- Landscape (4K 16:9): [pending Drive upload — this session doesn't have upload access; links added after the fellow uploads]
- Vertical (4K 9:16): [pending Drive upload — this session doesn't have upload access; links added after the fellow uploads]

This video covers a bug found and fixed today (J1) in Project 29's regulatory intelligence
pipeline. H1 (2026-12-02) made `impact_level IN ('Critical','High')` the authoritative "high
priority" gate for sending alert emails. I1 (2026-12-07) caught one sibling node —
`Layer 2 - LLM Re-Score` — still using the old `urgency_score > 6` gate and fixed it. Today, J1
found a THIRD place with the same stale gate: the `Generate HTML Report` n8n node that builds the
daily `mycroft-report-<date>.html` digest file an operator actually reads. Its `highPriority`
filter — which feeds the "High Priority" stat card number, the "🔥 High Priority Items" section
header count, that section's item list, and the `high_priority` field in the JSON summary the node
hands back — still read `urgency_score > 6`. The fix is a single line: replace that filter's
condition with `impact_level === 'Critical' || impact_level === 'High'`, the same condition shape
H1/I1 already use elsewhere. Because all four downstream readers pull from the same `highPriority`
array, they inherit the fix at once. `High Priority Filter` (H1), `Layer 2 - LLM Re-Score` (I1), and
D1's unrelated fix to `Regulatory_QA/backend/app/crud.py`'s `get_stats()` dashboard API (a
completely different file/component, 2026-11-03) are untouched — this is a fourth, independent
sibling of the same root inconsistency, not a re-fix of any of them.

## What this covers (and what it deliberately leaves out)

Covered: the real `Generate HTML Report` node's `jsCode` filter, both pre-fix (`git show
57f260c:scripts/regulatory-intel/workflow.dev.json`) and post-fix (current, `4bd9a74`, on disk); the
exact diff (`git diff 57f260c 4bd9a74`, touching only this one filter line plus the new
`J1-VERIFICATION.md` doc); and this session's own independently re-run live-DB gate-comparison query
against the real `mycroft_intelligence` database (411 rows: old gate 119, new gate 131, 12 newly
covered, 0 regressions — an exact match to `J1-VERIFICATION.md`'s own reported numbers, including the
same 12 row ids as H1/I1). Two honest items at full weight: everything else in the node (the
HTML/CSS templating, `critical`, `enforcement`, `crypto`, `withDeadlines`, `categoryCount`/
`topCategories`, `sourceStats`) and D1's unrelated fourth-place fix are explicitly out of scope —
untouched and not re-evaluated here — and this video makes no claim that an operator was observed to
actually miss a real alert because of the digest's undercount.

Deliberately left out: no claim that this bug was observed to cause a real missed-alert incident
reaching a real operator in production — this closes a confirmed, reproducible structural undercount,
verified by independently re-running the gate-comparison logic against the real database this
session, not an observed incident. No row titles are shown in this video (those 12 rows' real titles
were already shown in H1's companion video) — this video's new content is the `Generate HTML Report`
mechanism and the three-place timeline.

## Production state

- Plan: **approved (Gate P)** — script/claims signed 2026-12-15 (self-approved — this video's own
  planning pass stands in for the fellow's review, same one-person-pipeline convention as every
  prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; both honest limits kept at full weight, no
  softening
- Narration approval: **approved** — the fellow reviewed and approved the Kokoro `af_bella` voice
  for this episode's narration text 2026-12-16, in her own session, before generation. Review and
  sign-off for this episode are recorded here in plain prose, the same convention this series used
  for the 20 weeks before last week's one-off `metadata.approvals` schema experiment — that schema
  was retired this week (see "A note on this week's approvals schema" below).
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 9/9 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `DigestLostCount_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  172.375s**, h264/aac. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `DigestLostCount_SaiPranaviJ.mp4` — **2160x3840, 24fps, 172.291667s** (identical runtime to the
  landscape master within frame-rounding — all 9 beats kept, no drops, no duration cap). GATE V on
  the true clean master: **0 BLOCKER, 0 MAJOR**.
- Personally re-verified (not just trusting the build report): reviewed both real contact sheets and
  a directly extracted B08 frame from both final deliverables — B05's live-DB comparison table
  (119/131/12-0, "exact match"/pushed-to-fork lines, matching this session's own `psql` output
  exactly) and the honest-limit/takeaway cards — in the landscape master, plus the full vertical
  contact sheet. "Sai Pranavi J." and "@HumanitariansAI" confirmed correct everywhere they appear,
  both aspects. Real defects were found and fixed before finalizing (not false positives): landscape
  B04 GATE B top-edge margin, landscape B02/B03 GATE V underfill/edge-bleed (plus a self-inflicted
  B02 regression from an early fix attempt, caught and corrected on the same pass), and vertical
  B05/B06/B07/B08 underfill (with B08 needing a second round) — all fixed and re-confirmed GATE V
  clean; see `FRICTIONAL.md`/`BUILD-LOG.md`.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.
  `mycroft` commit `4bd9a74` IS already pushed to the fork remote — stated accurately, not left as
  an open item.

## A note on this week's approvals schema

Last week's episode introduced a structured `metadata.kind: "fellows"` / `metadata.approvals` schema
for recording voice/notes sign-off, modeled on the toolkit's `fellows`-skill approval gate. Partway
through this week's build, that schema was found to structurally not fit this series: it assumes a
Professor Bear content-review loop (`professor_notes`) that doesn't exist for this fellow's solo
weekly-work-report format, and it hard-codes specific beats as "feedback" regardless of what they
actually contain. Asked directly, the fellow chose to drop the schema entirely rather than keep
adapting it episode to episode. This episode's `beat_sheet.json` carries no `kind` or `approvals`
field; review and sign-off are recorded here in prose instead, matching every prior week before last
week. This is a one-time format correction, not a reduction in review rigor — the same real
human-review step (the fellow approving the voice and content before narration generation) happened
this week as every week; only the paperwork's own shape changed back.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering (recognizing that
`Generate HTML Report`'s own `highPriority` filter was the third stale copy of this pattern,
confirming the four-place fan-out this causes in the digest, the fix itself, and closing it today as
J1) is my own work on Project 29, done before this video session. I also reviewed and approved the
Kokoro voice for this episode's narration text before it was generated, and made the call to retire
this week's experimental approvals schema back to plain prose.

**AI tools/voices used and what they generated:** Claude Code authored all 9 Manim scenes (both
aspects), re-ran the live `psql` gate-comparison query against the real `mycroft_intelligence` DB
used in B05, read and quoted the real `Generate HTML Report` `jsCode` used in B03/B04, confirmed via
`git fetch fork` that commit `4bd9a74` is live on the fork remote, ran the full render/compile/QC
pipeline (narration itself was generated in the fellow's own session, not by this one), and wrote
this paperwork set. Nothing in the pipeline fabricated or altered the underlying workflow, code, or
verification results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for the real layout/timing
defects caught and fixed by GATE A/B/V during this build, including a self-inflicted regression
(an overly broad auto-scale fix) that was caught and corrected before the master shipped, and a
process mistake (building the first vertical pass at review resolution instead of final-master
resolution) caught via `ffprobe` before it reached a deliverable.

**What remains unverified or failed:** the HTML/CSS templating, `critical`/`enforcement`/`crypto`/
`withDeadlines`/`categoryCount`/`sourceStats`, `High Priority Filter` (H1) and `Layer 2 - LLM
Re-Score` (I1) themselves, and D1's `get_stats()` fix were not re-evaluated or re-tested this
session — they're explicitly out of scope for J1. See `FACTCHECK.md`/`BUILD-LOG.md`.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2026-12-15/16
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session; the fix is already committed and pushed, `4bd9a74`),
  `scripts/regulatory-intel/J1-VERIFICATION.md` — see `SOURCES.md`/`FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Live verification: this session's own `psql` query against `localhost:5431/mycroft_intelligence`
  (read-only, `SELECT`-only), captured in `verification/j1_gate_comparison_output.txt`
- Commands: Kokoro TTS generated in the fellow's own session; `ffmpeg -f lavfi -i anullsrc ...`
  (B00 silent track); `./art run <reel>` (landscape review + QC gates); `./art vertical <reel>` +
  `./art run <reel>/vertical --height 3840` (vertical review + QC gates); true final masters for
  both aspects built manually via `ffmpeg -f concat` from the rendered clips + master audio track,
  then checked with `final_frame_check.py --lenient` — see `BUILD-LOG.md` for the exact commands and
  full gate history
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time
  log)

## Watch and review

- Landscape — `deliverables/landscape/DigestLostCount_SaiPranaviJ.mp4` — 3840x2160 —
  172.375s — SHA-256 `71e7cb741c15fb2611a3e5df2178eec390c6223d1572a4c8ff8e5ac28b1e6e24`
  (sidecar `.verified.json`)
- Vertical — `deliverables/vertical/DigestLostCount_SaiPranaviJ.mp4` — 2160x3840 —
  172.291667s — SHA-256 `cc19787916ff3d33ed6da11b1b1cf7d4df3250ac4894b3633d49567fbfb2b302`
  (sidecar `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against the real `workflow.dev.json` (`Generate HTML Report`
  node condition) and this session's own live-DB re-verification
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/j1_gate_comparison_output.txt` — this session's own live `psql` query and its
  captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
