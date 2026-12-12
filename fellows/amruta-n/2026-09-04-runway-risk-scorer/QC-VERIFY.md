# QC-VERIFY — runway-risk-scorer-week-4

**This is NOT a `staged.json`.** No staging machinery exists in this repo
(`./art post`, `youtube/TOPOST/` and the `staged.json` writer live in the private
`brutalist.yt` sibling — see `docs/PUBLISHING.md`). Re-confirmed this session:
`./art` has no `post` subcommand, there is no `youtube/` directory, and
`TOPOST` / `staged.json` appear in this toolkit only as prose in
`RENDER-4K-AND-UPLOAD.md`, `RENDER-TARGETS.md` and `docs/PUBLISHING.md` — never as
code. The values below are direct measurements taken by Claude with ffprobe and
the toolkit's own Gate V, recorded here because the real QC record could not be
produced. A publisher must NOT treat this file as the handoff contract.

Verified: 2026-09-15 · master md5 `2e960c5506582a8bad07fbf0e841ff15`

| staged.json field | Measured value | How |
|---|---|---|
| `resolution` | **3840x2160** | ffprobe on the master |
| `all_beats_4k` | **true** | all 18 beat files (9 `media/` + 9 `clips/`) probed = 3840x2160; 0 exceptions |
| `markers_clean` | **true** | Gate V 0 BLOCKER / 0 MAJOR on master + full-res corner crops vs slate at t=8.9s / 80s / 150s: timecode (top-right) and beat labels (bottom-left) absent in all six bands |
| `gate_t` | **n/a — gate absent** | `TYPECHECK.md` appears only in SKILL.md prose; not wired into `run.sh` or `compile.py`. Never ran, so cannot be "pass" |
| `status` | **rendered, NOT staged** | no staging path exists here |

## Master

- Path: `<toolkit>/renders/runway-risk-scorer-week-4.mp4`
- Copy: `<this folder>/runway-risk-scorer-week-4.mp4` (md5 identical)
- 165.42s (2:45) · h264 · yuv420p · 24fps · 9,620,181 bytes
- Audio: AAC stereo 48kHz · per-beat timeline, source audio preserved
- 9/9 beats filled, 0 slates

## Caveats carried into this build

1. **GATE F** was satisfied by paperwork written during this session — week 4 had
   no `FACTCHECK.md`, `SHOTLIST.md` or `PROMPTS.md` before this pass.
   `FACTCHECK.md` is 31 rows (20 ✅ / 3 ⚠️ / 8 📝). Rows 7, 14 and 26 are
   author-attested and not independently verified.
2. **Row 25 is load-bearing — the reel breaks its own rule.** BVDT claims the
   recipe is now `RUNNABLE-SAMPLE` "because the evidence says so". Week 3's own
   ladder (B05) is DRAFT → *TODOs closed* → SPECIFIED → *full sample run logged* →
   RUNNABLE-SAMPLE, and week 3 ended at `status: DRAFT` / `todos_open: 5`. This
   week closes 3 of those 5 on screen and shows **no status header at all**. So the
   episode whose thesis is "earn the label with evidence, not confidence" asserts a
   two-rung jump, skipping SPECIFIED, on its one unevidenced claim. Across the
   series: DRAFT→SPECIFIED→DRAFT→RUNNABLE-SAMPLE. Fix by showing the updated spec
   header, as week 3's B04 did.
3. **Row 26 is why row 25 matters.** BVDT credits "the tests, the audit, and the
   logged run". The tests (B04) and audit (B05) are shown; the **logged run** is
   not — the same `RUN_LOG.md` gap flagged in week 2's factcheck (row 17) and
   week 3's (row 19), now promised in three consecutive episodes.
4. **Row 3 — "last week" points at the wrong episode.** B00's "last week I built a
   runway-risk scorer that refuses to give a verdict" describes week 2's human gate
   and the unnumbered `runway-risk-scorer` reel (2026-08-22), not week 3
   (2026-08-21), whose own B00 says "I wrote almost no new scoring code."
   Defensible by date, confusing in the numbered series.
5. **Row 11 — the only external-world claim in the reel.** B02's "quiet is often
   the first warning sign, before a layoff or a missed raise" is an unsourced
   empirical generalisation. Weeks 2 and 3 asserted no external facts at all.
6. **Synthetic fixtures read as real companies.** `harbor-ai`, `lumen-labs`,
   `vela-systems`, `orphan-co` are test data carrying invented funding events
   ("2026 layoff signal", "Series C + launch in 2026"). Worth stating in the
   description.
7. **Presentation notes** (rows 13, 20, 24): "positive" velocity means *busy*, not
   *healthy* — `harbor-ai` scores positive because of a layoff; B04 shows only the
   post-fix 7/7 board, so the evidence a test ever failed is a code comment rather
   than a captured failing run; B05's spoken audit categories (dead links, future
   dates, stale) do not match the shown ones (Stale, Unvalidated, Hard problems).
8. **Gate V on the draft** reported 18/18 edge-bleed BLOCKERs — all one signature.
   False positive: it was measuring the review cut's own burned-in corner markers.
   Same gate on the clean master returns 0/0.
9. **Toolkit bug, same as week 3.** `./art final` dies with
   `'charmap' codec can't decode byte 0x8f` because `require_paperwork()` in
   `runtime/scripts/build_safety.py:213` calls `p.read_text()` with no `encoding=`,
   so a cp1252 locale cannot read a `FACTCHECK.md` containing the ⚠️ glyph its own
   format prescribes. Run with `PYTHONUTF8=1`; the toolkit was not modified.
10. **Glyph check.** B01 renders `Confidence ≠ evidence` correctly at full
    resolution (verified by crop) — the `≠` is new to this week's copy.
11. **Motion histogram advisory** (non-blocking): `remotion` carries 9/9 beats
    (100%), over the ~40% single-language cap in `MOTION.md`. Weeks 2 and 3 shipped
    the same profile.
12. **Not uploaded.** Nothing was sent anywhere.
