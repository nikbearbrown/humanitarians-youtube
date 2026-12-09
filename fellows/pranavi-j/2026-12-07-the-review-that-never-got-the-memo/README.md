# Weekly Work Report: The Review That Never Got the Memo

**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement still being
confirmed with the program as of 2026-12-07.
**Presented to PM/group this week:** No.
**Fellow:** Sai Pranavi J.
**Week ending:** December 7, 2026
**Project:** Project 29 — Financial Regulatory Intelligence System (`mycroft` repo,
`scripts/regulatory-intel/workflow.dev.json`'s `Layer 2 - LLM Re-Score` n8n node)
**Source status:** Real engineering work. Every claim traces to today's I1 fix (found and fixed
2026-12-07, commit `57f260c` on `feature/regulatory-intelligence-hardening`, on top of H1's
`ea887d4`) and this session's own live re-verification: a direct query against the real
`mycroft_intelligence` DB (`localhost:5431`) and a direct read of the real, current
`workflow.dev.json`. **I1 is committed AND pushed to the fork remote**
(`github.com/SaiPranaviJeedigunta/mycroft`), confirmed this session via `git fetch fork` — unlike
last week's H1, there is no "not yet pushed" caveat this time.

## Watch

- Landscape (4K 16:9): [Drive folder](https://drive.google.com/drive/folders/1gG6bZWfyQCGkFF9Q1zUiX7puPsSudaNa)
- Vertical (4K 9:16): [Drive folder](https://drive.google.com/drive/folders/1lPhY4Smw2dJe8eBtYS_Nxkqy1CyZUqcU)

This video covers a bug found and fixed today (I1) in Project 29's regulatory intelligence
pipeline. Last week's H1 fix (2026-12-02) changed the `High Priority Filter` n8n node to gate
alerting on `impact_level IN ('Critical','High')` instead of `urgency_score > 6`, specifically to
unlock 12 items (6 Critical, 6 High) that sat at baseline urgency score but were genuinely
high-impact. Nobody updated the sibling `Layer 2 - LLM Re-Score` node — the node that decides which
alerting items get an Ollama-based false-positive safety check before they go out. It still gated
on the pre-H1 condition, `urgency_score > 6`. Net effect: the exact same 12 items H1 unlocked now
reach the alert path (correct, per H1) but are structurally guaranteed to **never** get the LLM
false-positive review that every other alerting item gets — removing their one safety net at
exactly the moment they became alert-eligible. The fix replaces the re-score node's condition
(`if (json.urgency_score > 6)`) with the same condition shape `High Priority Filter` already uses
(`if (json.impact_level === 'Critical' || json.impact_level === 'High')`), leaving the Ollama call,
fail-open error handling, and output fields untouched.

## What this covers (and what it deliberately leaves out)

Covered: the real `Layer 2 - LLM Re-Score` node's `jsCode` condition, both pre-fix (`git show
ea887d4:scripts/regulatory-intel/workflow.dev.json`) and post-fix (current, `57f260c`, on disk);
the exact diff (`git diff ea887d4 57f260c`, touching only this one node's `if` condition); and this
session's own independently re-run live-DB gate-comparison query against the real
`mycroft_intelligence` database (411 rows: old re-score gate 119, new re-score gate 131, exact
parity with the 131 rows that actually alert post-H1, 12 newly covered, 0 regressions — an exact
match to `I1-VERIFICATION.md`'s own reported numbers, including the same 12 row ids). Two honest
items at full weight: everything else in the node and pipeline (the Ollama prompt, `detectTriggers()`,
fail-open handling, output fields, `High Priority Filter` itself, and how `impact_level`/
`urgency_score` actually get computed) is explicitly out of scope — untouched and not re-evaluated
here — and this video makes no claim that the bug was observed causing a real false positive to
slip through, uncaught, in production.

Deliberately left out: no claim that this bug was observed to cause a real missed false-positive
catch reaching a real end user in production — this closes a confirmed, reproducible structural
gap, verified by independently re-running the gate-comparison logic against the real database this
session, not an observed incident. No row titles are shown in this video (those 12 rows' real
titles were already shown in last week's H1 companion video) — this video's new content is the
Layer 2 mechanism and the parity claim.

## Production state

- Plan: **approved (Gate P)** — signed 2026-12-07 (self-approved — this video's own planning pass
  stands in for the fellow's review, same one-person-pipeline convention as every prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; both honest limits kept at full weight, no
  softening
- Narration approval: **approved** — Kokoro `af_bella`, locked 2026-12-07
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 9/9 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `ReviewGateDrift_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  167.458333s**, h264/aac. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `ReviewGateDrift_SaiPranaviJ.mp4` — **2160x3840, 24fps, 167.458333s** (identical duration to the
  landscape master — all 9 beats kept, no drops, no duration cap). GATE V on the true clean master:
  **0 BLOCKER, 0 MAJOR**.
- Personally re-verified (not just trusting the build report): reviewed both real contact sheets
  and extracted real frames from both final deliverables — B05's live-DB comparison table (119/
  131/12-0, "exact match" parity line, matching this session's own `psql` output exactly) and the
  honest-limit/takeaway cards — in the landscape master, plus the full vertical contact sheet.
  "Sai Pranavi J." and "@HumanitariansAI" confirmed correct everywhere they appear, both aspects.
  Real defects were found and fixed before finalizing (not false positives): landscape B02/B03/B05
  underfill (53%/48%/55%, below the 55% floor), and vertical B02/B04/B05 underfill (55%/52%/48%)
  followed by a genuine B04 edge-bleed caused by that same underfill fix's larger fonts — all
  fixed and re-confirmed GATE V clean; see `FRICTIONAL.md`/`BUILD-LOG.md`.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.
  `mycroft` commit `57f260c` IS already pushed to the fork remote — stated accurately, not left as
  an open item.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering (recognizing that
H1's gate change left the sibling LLM re-score node stale, confirming the keyword-review gap that
results, the fix itself, and closing it today as I1) is my own work on Project 29, done before this
video session.

**AI tools/voices used and what they generated:** Claude Code authored all 9 Manim scenes (both
aspects), re-ran the live `psql` gate-comparison query against the real `mycroft_intelligence` DB
used in B05, read and quoted the real `Layer 2 - LLM Re-Score` `jsCode` used in B03/B04, confirmed
via `git fetch fork` that commit `57f260c` is live on the fork remote, generated the Kokoro
`af_bella` narration audio, ran the full render/compile/QC pipeline, and wrote this paperwork set.
Nothing in the pipeline fabricated or altered the underlying workflow, code, or verification
results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for any real layout/timing
defects caught and fixed by GATE A/B/V during this build.

**What remains unverified or failed:** the Ollama prompt template, `detectTriggers()`, the
fail-open error handling, the `llm_reviewed`/`llm_verdict`/`llm_downgrade` output fields,
`High Priority Filter` itself, and `determineImpactLevel()`/`calculateBasicUrgency()` were not
re-evaluated or re-tested this session — they're explicitly out of scope for I1 (H1's and G1/D1's
domain, respectively). See `FACTCHECK.md`/`BUILD-LOG.md`.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2026-12-07
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session; the fix is already committed and pushed, `57f260c`),
  `scripts/regulatory-intel/I1-VERIFICATION.md` — see `SOURCES.md`/`FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Live verification: this session's own `psql` query against `localhost:5431/mycroft_intelligence`
  (read-only, `SELECT`-only), captured in `verification/i1_gate_comparison_output.txt`
- Commands: `python3 brutalist/runtime/scripts/generate_audio_kokoro.py <reel>` (Kokoro TTS),
  `ffmpeg -f lavfi -i anullsrc ...` (B00 silent track), `./art run <reel>` (landscape review + QC
  gates), `./art vertical <reel>` + `./art run <reel>/vertical` (vertical review + QC gates) — see
  `BUILD-LOG.md` for the exact final-master build commands used this session
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time
  log)

## Watch and review

- Landscape — `deliverables/landscape/ReviewGateDrift_SaiPranaviJ.mp4` — 3840x2160 —
  167.458333s — SHA-256 `8ac4b26294d8b0d19c25288d2bb8b08b1ab23311cdc7a4a949f42421b1c758e8`
  (sidecar `.verified.json`)
- Vertical — `deliverables/vertical/ReviewGateDrift_SaiPranaviJ.mp4` — 2160x3840 —
  167.458333s — SHA-256 `21f8cee1aa6f01f3910ce290b98397ae9953a495b3d4873a5a4ed0f99b9cf4ca`
  (sidecar `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against the real `workflow.dev.json` (`Layer 2 - LLM
  Re-Score` node condition) and this session's own live-DB re-verification
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/i1_gate_comparison_output.txt` — this session's own live `psql` query and its
  captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
