# FACTCHECK — testing-an-ai-agent-on-data-it-has-never-seen

AI Debt Tracker, week 8. Every number that reaches a frame, traced to the author's own
file. Sources: `pantry/adt-w8-{once,results,where,groups}.svg`, `narration_script.md` (note
block and source table), `description.txt`, `README.md`, `FRICTIONAL.md`.

`figdata.json` is the single place a number is typed. `build_beat_sheet.py` reads it and
nothing else, and asserts the relationships listed in the right-hand column.

**All 16 bars across the four figures were recomputed as ratios from their own geometry
and had to agree with their printed values before any number here was accepted.** Rows
1–4 record that check.

| # | Claim | Source | Checked |
|---|---|---|---|
| 1 | `adt-w8-once.svg` bar widths | the SVG itself | 400/400 → 240.0 of 240 ✓ · 398/400 → 238.8 ✓ · 12/12 → 240.0 ✓ |
| 2 | `adt-w8-results.svg` bar widths | the SVG itself | 95.7% → 248.8 of 260 ✓ · 91.6% → 238.2 ✓ · 73.8% → 191.9 ✓ |
| 3 | `adt-w8-where.svg` bar widths | the SVG itself | scale 483: 483→240.0 ✓ · 159→79.0 ✓ · 78→38.8 ✓ · 43→21.4 ✓ · 38→18.9 ✓ |
| 4 | `adt-w8-groups.svg` bar widths | the SVG itself | 82.9→199.0 of 240 ✓ · 89.2→214.1 ✓ · 71.6→171.8 ✓ · 92.2→221.3 ✓ |
| 5 | 400 of 400 episodes, 0 crashes | once.svg; `docs/test_results.md` | asserted `got == of == 400`, `crashes == 0` |
| 6 | 398 of 400 company records | once.svg | asserted `got < of`; the shortfall must equal the 2 refused |
| 7 | 12 of 12 sector records | once.svg | asserted `got == of` |
| 8 | **276 minutes over 3 sessions (47 + 43 + 185)** | script notes | **47+43+185 = 275, not 276.** Each length is rounded to the minute. The build asserts `abs(sum − total) <= 2` and the frame NEVER draws them as an addition — three proportional widths, total stated separately. See row 30. |
| 9 | Two memory stops, after 34 and after 81 quarters | FRICTIONAL.md | two stops → three sessions, asserted |
| 10 | Every quarter ran once | FRICTIONAL.md; README | the legitimacy condition for a one-pass test; on B01 and in B09 |
| 11 | 400 = 100 AI-25 + 300 other quarters | description.txt | asserted |
| 12 | Frozen tree: 48 files, 0 changed; week 7 grader amendment logged | description.txt | on B01's foot, not a bar |
| 13 | Recall v1 73.8 · B0 91.6 · B1 95.7 · A4 95.7 | description table; results.svg | asserted v1 < B0; asserted A4 == B1 to 1e-9 and that they stay separate rows |
| 14 | Precision v1 91.0 · B0 92.6 · B1 92.7 · A4 91.4 | description table | asserted `|B0 − v1| < 0.03` — this is what B05 exists to explain |
| 15 | Total debt within 2%: 174 / 169 / 163 / 133 **of 358** | description table | 358 ≠ 329 ≠ 400, asserted; the column head carries 358 on the frame |
| 16 | **329** graded bond by bond | description.txt | the recall/precision denominator; on B02's subtitle and column heads |
| 17 | v1 − B0 = −17.8 (−22.8 to −13.2) | script notes; results.svg | asserted `hi < 0`. **This is the week's inversion** — the first interval in the series clear of zero |
| 18 | A4 − v1 = +21.9 (+17.4 to +26.8) | script notes; groups.svg | asserted `lo > 0` |
| 19 | **v1 − B1 = −21.9 (−26.8 to −17.4)** | description.txt | **On no frame.** It is the exact mirror of row 18 to one decimal, because B1 and A4 land on the same 95.7%. Two numerically identical comparisons on one frame would read as two pieces of evidence. Row 18 is the one the diagnosis needs. *Say if you want both.* |
| 20 | A4's start is borrowed from the answer key | description.txt | asserted: A4's note must contain "answer key", on every frame that shows it |
| 21 | B2 one call per document, 93.3%, AI-25 only | description.txt | a labelled foot line on B02, never a table row |
| 22 | 801 bonds by cause: 483 / 159 / 78 / 43 / 38 | where.svg; description.txt | asserted sum == 801 and 483 > 318 |
| 23 | Mastercard 24 of 24 found, none with a year | where.svg; `DESIGN.md` P69 | asserted `got == of` |
| 24 | 1,529 of 4,700 opening bonds had no year | where.svg | ≈ one third; stated as "a third" aloud, as the exact figures on the frame |
| 25 | The 483 sit in 81 episodes | script notes | B04 subtitle only, never a bar — it counts episodes among a frame of bond counts |
| 26 | The grader pairs on issuer and due year | script notes | the mechanism B05 draws; recall falls, precision holds |
| 27 | AI-25: 82.9 vs 89.2, −6.3 (−18.5 to +5.2) | groups.svg | asserted `lo < 0 < hi` — **crosses zero, so "no difference shown"** |
| 28 | Other 75: 71.6 vs 92.2, −20.6 (−26.2 to −15.5) | groups.svg | asserted `hi < 0` |
| 29 | "Tuned on AI-25" is the author's reading | FRICTIONAL.md, in those words | labelled as a reading on B06's foot |
| 30 | Investigators +0.1 (A1, 400) · exhibits +0.4 (A2, AI-25) | script notes; groups.svg | each asserted an order of magnitude below the 17.8 deficit |
| 31 | 1.11× faster: 9.1 vs 8.2 minutes on 16 episodes | script notes | the ratio is re-derived from the two times, not accepted as typed |
| 32 | A5 not run; v1 is qwen3:4b everywhere | description.txt | foot line on B07 |
| 33 | P71 — 40 quarters lost to a 7-second empty SEC reply | FRICTIONAL.md | foot line on B07, with "all 40 finished on resume" and "v1's own run was not touched" |
| 34 | The two refused records are Goodyear and Occidental (P70, P68) | description.txt | B01's row note and B08; no frame names a third |
| 35 | Defect ids in use: P68, P69, P70, P71 | DESIGN.md per the author | the build scans figdata.json for `P\d\d` and fails on any other |
| 36 | Gate CLEARED by Om Mali after manual review (recorded 2026-12-05); v1 tag not made | README; FRICTIONAL.md; description.txt; `logs/RUN_LOG.md` | B08's gate box, the largest object on that frame |
| 37 | **v1's week 7 dev recall: 90.9% (FRICTIONAL) vs 90.1% (week 7's own build)** | FRICTIONAL.md vs the week 7 reel | **Unresolved, and on no frame.** B03 refers to last week only as "every interval crossed zero", which both figures support. The author's to settle. |
| 38 | Cost table | description.txt mentions it | no frame uses a cost figure |

---

## Open for the author

- **Row 37** — the week 7 development recall is recorded two ways across two files. Nothing
  in this reel depends on it, so the build is correct either way, but one of the two files
  is wrong.
- **Row 19** — the B1 paired difference is off every frame by choice. Say if you want it on.
- **Row 8** — the three session lengths do not add to the stated total. Rounding is the
  obvious explanation and the reel is built on that assumption; the underlying log would
  settle it.

Carried forward and still open: **week 6 FACTCHECK row 22** — `FRICTIONAL.md` splits the 21
settled questions 19+2 while `description.txt` splits them 17+2+2. No frame in that reel
draws a breakdown, so it is correct either way.
