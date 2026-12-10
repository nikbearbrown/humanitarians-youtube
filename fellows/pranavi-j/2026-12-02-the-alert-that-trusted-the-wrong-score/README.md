# Weekly Work Report: The Alert That Trusted the Wrong Score

**Addendum (2026-12-04):** commit `ea887d4` was pushed to the fork remote
(`github.com/SaiPranaviJeedigunta/mycroft`) on 2026-12-04, two days after this video was
finalized. The video's own narration (B06) and the rest of this document below reflect the
pre-push state as of the 2026-12-02 build — accurate at the time, not re-recorded for this.
`RENEWAL.md`'s evidence table has been updated to the current, post-push state.

**Fellow:** Sai Pranavi J.
**Week ending:** December 2, 2026
**Project manager:** TBD — Shraddha is no longer the PM for this project; replacement being
confirmed with the program (see [HOURS.md](../HOURS.md) and the Dec 2026 Frictional PM reporting
requirement). Update this line once confirmed.
**Presented to PM/group this week:** No.
**Project:** Project 29 — Financial Regulatory Intelligence System (`mycroft` repo,
`scripts/regulatory-intel/workflow.dev.json`'s `High Priority Filter` n8n node)
**Source status:** Real engineering work. Every claim traces to today's H1 fix (found and fixed
2026-12-02, commit `ea887d4` on `feature/regulatory-intelligence-hardening`, on top of G1's
`ae470ff`) and this session's own live re-verification: a direct query against the real
`mycroft_intelligence` DB (`localhost:5431`) and a direct read of the real, current
`workflow.dev.json` (both the fixed node and the scorer's `jsCode`). **H1 is committed locally —
it has NOT been pushed to the fork remote yet.** That push is a human decision this session did not
take.

## Watch

- Landscape (4K 16:9): [Drive folder](https://drive.google.com/drive/folders/1c_SPYgJGI_kR8E40gbZSQKXtelgG_HZg)
- Vertical (4K 9:16): [Drive folder](https://drive.google.com/drive/folders/1CmqM7LLMe5AbU0jRdhKR0-zxnbCfECXu)

This video covers a bug found and fixed today (H1) in Project 29's regulatory intelligence
pipeline. D1 (2026-11-03), F1 (2026-11-19), and G1 (2026-11-24) all fixed bugs where a different
component trusted the wrong or a stale signal; H1 is a different root cause again, in a different
component from any of them: the `High Priority Filter` n8n IF node — the sole gate deciding whether
a scraped feed item reaches `Generate Email` and triggers an alert — checked only
`urgency_score > 6` (numeric) ANDed with the `llm_downgrade` exclusion. It never read
`impact_level`, the field D1/F1/G1 all independently treat as the authoritative severity signal.
The scorer's keyword-based `determineImpactLevel()` marks an item `'Critical'` off a 6-word `fraud`
keyword category (`fraud, misrepresentation, ponzi, manipulation, insider trading, scheme`), while
`calculateBasicUrgency()` only bumps the numeric score for 2 of those words, checked as literal
substrings (`fraud` or `manipulation`). An item whose text says "Ponzi scheme" or "insider trading"
— with neither literal substring present — gets marked Critical while `urgency_score` stays at the
scorer's baseline of 5 or 6, below the gate's `> 6` cutoff, and silently never alerts anyone. The
fix replaces the node's numeric condition with a string/regex condition on `impact_level`
(`^(Critical|High)$`), keeping `combineOperation: "all"` and the `llm_downgrade` exclusion
unchanged — only the field the gate reads changes.

## What this covers (and what it deliberately leaves out)

Covered: the real `High Priority Filter` node condition, both pre-fix (`git show
ae470ff:scripts/regulatory-intel/workflow.dev.json`) and post-fix (current, on disk); the real
`determineImpactLevel()`/`calculateBasicUrgency()`/`keywordCategories.fraud` source from the
scorer node's `jsCode`, quoted verbatim — this is this video's own research finding beyond what
`H1-VERIFICATION.md` itself quotes in prose; the exact diff (`git diff ae470ff ea887d4`, 8 lines,
touching only the `High Priority Filter` node); and this session's own independently re-run
live-DB gate-comparison query against the real `mycroft_intelligence` database (411 rows: old gate
119, new gate 131, 12 newly included, 0 newly excluded — an exact match to `H1-VERIFICATION.md`'s
own reported numbers, including the same 12 row ids). Two honest items at full weight: scoring
itself (`determineImpactLevel()`/`calculateBasicUrgency()`) is explicitly out of scope — G1/D1's
domain, not touched or re-evaluated here — and the fix is committed locally only, not yet pushed to
the fork remote.

Deliberately left out: no claim that this bug was observed to cause a real missed alert reaching a
real end user in production — this closes a confirmed, reproducible defect, verified by
independently re-running the gate-comparison logic against the real database this session, not an
observed incident. No claim that H1 has been pushed, merged, or deployed anywhere — it is committed
locally only. The two example row titles shown (B05) are real, already-public SEC/FINRA-style
regulator feed headlines, shown only as evidence the newly-included rows are genuine enforcement
items, not fixture noise — no private data, no real individual implicated by name beyond what's
already public in those feed titles.

## Production state

- Plan: **approved (Gate P)** — signed 2026-12-02 (self-approved — this video's own planning pass
  stands in for the fellow's review, same one-person-pipeline convention as every prior episode)
- Fact-check gate: **resolved** — see `FACTCHECK.md`; both honest limits kept at full weight, no
  softening
- Narration approval: **approved** — Kokoro `af_bella`, locked 2026-12-02
- Voice: **Bella (`af_bella`)** — persistent for this fellow's whole report series
- Previz: **complete** — 9/9 beats real Manim, no slates, both aspects
- Final render — **16:9 landscape:** `AlertSeverityGate_SaiPranaviJ.mp4` — **3840x2160, 24fps,
  180.041667s**, h264/aac. GATE V on the true clean master: **0 BLOCKER, 0 MAJOR**.
- Final render — **9:16 vertical (full-length, native portrait, not a Shorts cut):**
  `AlertSeverityGate_SaiPranaviJ.mp4` — **2160x3840, 24fps, 180.041667s** (identical duration to the
  landscape master — all 9 beats kept, no drops, no duration cap). GATE V on the true clean master:
  **0 BLOCKER, 0 MAJOR**.
- Personally re-verified (not just trusting the build report): reviewed both real contact sheets and
  extracted real frames from both final deliverables — B05's live-DB comparison table (119/131/12-0,
  matching this session's own `psql` output exactly) and B08's sign-off card — in the landscape
  master, plus the full vertical contact sheet. "Sai Pranavi J." and "@HumanitariansAI" confirmed
  correct everywhere they appear, both aspects. Two real defects were found and fixed before
  finalizing (not false positives): landscape `B02`/`B03` underfill (48%/52% safe-area fill, below
  the 55% floor) and vertical `B07`/`B08` underfill (39%/45%) — both fixed by enlarging fonts/
  padding/buffs and re-confirmed GATE V clean on the second pass; see `FRICTIONAL.md`/`BUILD-LOG.md`.
- Publishing: **not authorized** — masters stay in this folder only, ready for fellow/PM review.
  `mycroft` commit `ea887d4` is also **not yet pushed** to the fork remote — stated honestly, not
  invented as pushed/merged/deployed.

## Built under the toolkit's submission spec

This project follows the toolkit's official spec (`brutalist/docs/FELLOWS-SUBMISSION.md`,
effective 2026-09-07): `ProjectName_VolunteerName.mp4` naming (no date/aspect suffix), separate
`deliverables/landscape/` and `deliverables/vertical/` folders, and a true full-length 4K
2160x3840 vertical companion built via `./art vertical` (not a <=180s Shorts-style cut) — every
beat, no cuts, no added endcard.

## Human and AI work

**My decisions, implementation and verification:** the underlying engineering (finding the
wrong-field alert gate, confirming the keyword-list mismatch that lets `urgency_score` and
`impact_level` disagree, the fix itself, and closing it today as H1) is my own work on Project 29,
done before this video session.

**AI tools/voices used and what they generated:** Claude Code authored all 9 Manim scenes (both
aspects), re-ran the live `psql` gate-comparison query against the real `mycroft_intelligence` DB
used in B05, read and quoted the real scorer `jsCode` used in B03, generated the Kokoro `af_bella`
narration audio, ran the full render/compile/QC pipeline, and wrote this paperwork set. Nothing in
the pipeline fabricated or altered the underlying workflow, code, or verification results.

**What I rejected or corrected:** see `BUILD-LOG.md`/`FRICTIONAL.md` for any real layout/timing
defects caught and fixed by GATE A/B/V during this build.

**What remains unverified or failed:** `determineImpactLevel()` and the urgency-scoring keyword
lists themselves were not re-evaluated or re-tested this session — they're explicitly out of scope
for H1 (G1/D1's domain). This fix is committed locally only; it has not been pushed to the fork
remote, so it has not been reviewed on a pull request or merged. See `FACTCHECK.md`/`BUILD-LOG.md`.

## Reproduce

- Brutalist version/commit and date checked: this repo's `brutalist/` at the time of this build,
  2026-12-02
- Source: `mycroft` repo, `scripts/regulatory-intel/workflow.dev.json` (read-only — not modified by
  this video session; the fix is already committed locally, `ea887d4`),
  `scripts/regulatory-intel/H1-VERIFICATION.md` — see `SOURCES.md`/`FACTCHECK.md`
- Beat sheet and custom scene files: `beat_sheet.json`, `scenes.py` (landscape),
  `vertical/beat_sheet.json`, `vertical/scenes.py` (portrait)
- Live verification: this session's own `psql` query against `localhost:5431/mycroft_intelligence`
  (read-only, `SELECT`-only), captured in `verification/h1_gate_comparison_output.txt`
- Commands: `python3 brutalist/runtime/scripts/generate_audio_kokoro.py <reel>` (Kokoro TTS),
  `ffmpeg -f lavfi -i anullsrc ...` (B00 silent track), `./art run <reel>` (landscape review + QC
  gates), `./art vertical <reel>` + `./art run <reel>/vertical` (vertical review + QC gates) — see
  `BUILD-LOG.md` for the exact final-master build commands used this session
- Approvals and checks: see `FACTCHECK.md`, `BEAT-SHEET.md` (Gate P sign-off), `BUILD-LOG.md`
  (build history, bugs found/fixed, GATE V results), `FRICTIONAL.md` (contemporaneous build-time
  log)

## Watch and review

- Landscape — `deliverables/landscape/AlertSeverityGate_SaiPranaviJ.mp4` — 3840x2160 —
  180.041667s — SHA-256 `b9c5e0aca0f3d3482b0b22af2cb7ae22f700c317f10d32aedff24e14eb00ccd8`
  (sidecar `.verified.json`)
- Vertical — `deliverables/vertical/AlertSeverityGate_SaiPranaviJ.mp4` — 2160x3840 —
  180.041667s — SHA-256 `bb3ca784faeec1fb286b6809cdf7043b58a8dc1b59aa654900b8b74a88802cdc`
  (sidecar `.verified.json`)
- PM review status: pending
- YouTube 4K processing check: pending upload
- Professors' publication decision: pending

## Useful project files

- `BEAT-SHEET.md` — the narrative beat sheet as drafted and approved
- `beat_sheet.json` / `vertical/beat_sheet.json` — the same plan in the pipeline's structured
  schema, both aspects
- `FACTCHECK.md` — claim-level review against the real `workflow.dev.json` (node condition + scorer
  `jsCode`) and this session's own live-DB re-verification
- `SOURCES.md` — claim -> source mapping
- `SHOTLIST.md` / `PROMPTS.md` (and `vertical/` copies) — beat-by-beat medium/timing table and
  pantry/asset status
- `scenes.py` / `vertical/scenes.py` — the Manim source for both aspects
- `verification/h1_gate_comparison_output.txt` — this session's own live `psql` query and its
  captured real output
- `BUILD-LOG.md` — dated build decisions, bugs found and fixed, and gate history
- `FRICTIONAL.md` — contemporaneous, dated build-time friction log
- `STATUS.md` / `ToDo.md` — the toolkit's own per-beat fill ledger (`./art todo`)
