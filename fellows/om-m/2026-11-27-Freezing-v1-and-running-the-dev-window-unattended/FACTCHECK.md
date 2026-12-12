# Fact-check gate — freezing-v1-and-running-the-dev-window-unattended (AI Debt Tracker, week 7)

Every number spoken or shown is a prop injected from `figdata.json` by `build_beat_sheet.py`
under assertions. Nothing is typed into a scene. `figdata.json` transcribes the author's own
saved results as published in `pantry/adt-w7-*.svg` and in `narration_script.md`'s note
block, source table and `description.txt`; **each bar's geometry in those SVGs was
recomputed as a ratio and had to agree with its printed fraction before the value was
accepted. All 16 bars across the four figures re-derive.**

**Rows 2, 5, 8, 9, 10, 12, 16, 19 and 23 are the ones to read before signing.**
**Row 9 is this week's denominator trap. Row 10 is the claim the reel refuses to make.**

Verdict types, as in every earlier episode:

- `REPRODUCIBLE` — re-run the committed query/script against the AI Debt Tracker repository.
- `EXTERNALLY VERIFIABLE` — open the named filing or report and read it.
- `AUTHOR-ASSERTED` — a fact about the author's own plan, repo, run, or decision.

| # | Claim | Beat | Verdict | Source |
|---|---|---|---|---|
| 1 | The opening reader was missing bonds three ways: a debt table continued on the next page (P62), a convertible notes table scored off-topic (P63), and total debt taken from whatever row the model named (P64) | B01/B09 | REPRODUCIBLE | `docs/v1_run.md`; FRICTIONAL.md. All three are code; no prompt changed. |
| 2 | **On the same 94 opening reports, bonds found rose 89.7% → 96.8%** | B00/B01/B09 | REPRODUCIBLE — **read this one** | `docs/v1_run.md`; `pantry/adt-w7-opening.svg`, where both bars re-derive at a 240px track (215.3/240 = 89.7%, 232.3/240 = 96.8%). Week 6's model answers were reused wherever the candidate tables were unchanged; 13 were asked again, so the difference is the code. |
| 3 | Opening-reader precision rose 98.8% → 99.1% | B01 | REPRODUCIBLE | `description.txt` table. Not on the author's figure; carried in the reel only as part of the pair set. |
| 4 | Opening total debt within 2% rose 37 → 52 of 76 | B01/B09 | REPRODUCIBLE | `docs/v1_run.md`; the SVG bars re-derive (116.8/240 = 37/76, 164.2/240 = 52/76). |
| 5 | **These fixes were made on development data, so they are not an independent estimate** | B01/B08 | AUTHOR-ASSERTED — **read this one** | FRICTIONAL.md; narration_script.md notes. The caveat is drawn on the SAME frame as the gain. A gain shown without it is an overclaim, and week 8's test split is what would settle it. |
| 6 | Version 1 is 48 files hashed, the model digest and the settings, in `manifests/v1_freeze.json` | B02/B09 | AUTHOR-ASSERTED | `manifests/v1_freeze.json`. Not measured in figdata.json; the frame says so in its subtitle. |
| 7 | One frozen file, the grader, was narrowed ten minutes after the run started; the run never imports it, and the manifest records an amendment rather than hiding it | B02/B08/B09 | AUTHOR-ASSERTED | FRICTIONAL.md; narration_script.md notes ("Not said aloud" there — the reel says it aloud, because a freeze that quietly stopped matching would be worth less than no freeze). |
| 8 | **The v1 git tag is not made yet** | B02/B08/B09 | AUTHOR-ASSERTED — **read this one** | FRICTIONAL.md: "The git tag is mine to make, after review." The reel never says v1 was tagged, and B02 ends on this line. |
| 9 | **95 quarters ran; 94 opening reports were read; 76 of those are gradable on total debt; 45 quarters are graded bond by bond; 79 are graded on end-of-quarter total debt** | B01/B03/B05/B06 | REPRODUCIBLE — **read this one** | `docs/v1_run.md`; description.txt. **This week's denominator trap.** B01 and B05 both report a "total debt within 2%" and they are NOT the same measure — B01 is the opening reader against the report in front of it (of 76), B05 is the tracker at the end of the quarter (of 79). The two are relabelled on the frames as *Opening* and *End-of-quarter*, and the build asserts their denominators differ and their labels differ. |
| 10 | **v1's recall is 85.8% against week 6's 90.1% — and the paired interval runs −20.6 to +10.0, so NO DIFFERENCE IS SHOWN** | B00/B05/B06/B09 | REPRODUCIBLE — **read this one** | `docs/v1_run.md`. **This is the reel's framing assertion and it is a refusal, not a finding.** The build asserts BOTH that the point estimate is below week 6's AND that the interval straddles zero. The reel never says "worse". narration_script.md: 'Say "no difference shown", not "worse".' |
| 11 | Precision 93.8% against 95.5%, paired −1.6 (−5.5 to +0.9) — also crosses zero | B05/B06/B09 | REPRODUCIBLE | `docs/v1_run.md`. Asserted to straddle zero on the same terms as recall. |
| 12 | **Against B0, recall is −5.1 (−19.1 to +5.9) — that crosses zero too** | B06/B09 | REPRODUCIBLE — **read this one** | `docs/v1_run.md`. Drawn as the third interval, so the frame cannot be read as "v1 lost to last week but beat the baseline". |
| 13 | End-of-quarter total debt within 2%: v1 32 of 79, week 6 agent start 26, B0 40 | B05/B09 | REPRODUCIBLE | `docs/v1_run.md`; `pantry/adt-w7-accuracy.svg`, all six bars re-derive at a 260px track. The build asserts v1 > week 6 AND v1 < B0, so no frame can show the rise without the shortfall. |
| 14 | Week 6's **oracle start** (recall 97.9%, total debt 44 of 79) is on no frame | B05 | AUTHOR-ASSERTED | narration_script.md: "oracle start is on no figure." The author's own call; the build asserts the word never reaches B05's rows. It remains in `description.txt`, which is the author's. |
| 15 | 95 of 95 quarters completed, 0 crashes, 70 minutes, one session, 4 companies at a time on one model slot | B00/B03/B09 | REPRODUCIBLE | `docs/v1_run.md`; `logs/RUN_LOG.md`; the SVG bar re-derives at 240.0/240. "Overnight" is the design's word; it ran between about 2 and 3:20 am. |
| 16 | **Company signal records validated 94 of 95; sector records 12 of 12** | B00/B03/B04/B09 | REPRODUCIBLE — **read this one** | `docs/v1_run.md`; `contracts/signals_v1.schema.json` (draft 1.0); SVG bars re-derive (237.5/240 = 94/95, 240.0/240 = 12/12). The build asserts the refused record EXISTS — if company records ever validated 95 of 95, B03's closing line and the whole of B04 would be announcing something that did not happen. |
| 17 | The one refused record: TeraWulf, quarter ending September 2024, total debt −$111.16 m | B00/B04/B09 | REPRODUCIBLE | `docs/v1_run.md`; DESIGN.md P68. The build asserts the figure is NEGATIVE — a contract that only ever caught plausible-but-wrong numbers would be a different kind of check. |
| 18 | Its opening total was $72.3 m; three 8-Ks in the quarter each reported a loan repayment, $183.5 m in all, and the engine subtracted every one | B04/B09 | REPRODUCIBLE | `docs/v1_run.md`. The build asserts `opening − repaid ≈ reported` to within 0.1, and that `repaid > opening`. **The frame draws the three figures as a stack, NOT as an equation**: the components are rounded to 0.1 (72.3 − 183.5 = −111.2 against a recorded −111.16), so an equals sign would claim an exactness the source does not have. |
| 19 | **The contract did its job, so the author counts that half of the week's check as NOT MET** | B00/B03/B04/B08/B09 | AUTHOR-ASSERTED — **read this one** | FRICTIONAL.md: "I count the contract half of the check as not met." This is the author's own verdict on their own week, and the reel adopts it rather than softening it into "94 of 95 passed". |
| 20 | That record also sits inside the September 2024 sector total, which passed | B04 | REPRODUCIBLE | narration_script.md notes; description.txt. Drawn as B04's footnote. |
| 21 | Investigators now search twelve years of older filings: 135 opened, 5 repaid bonds found of 18 unknown exits, 13 still open | B07/B09 | REPRODUCIBLE | `docs/v1_run.md`; the SVG bar re-derives at 66.7/240 = 5/18. The build asserts 5 + 13 = 18. |
| 22 | 74 questions, 43 settled, 31 open; 32 of the 43 are bonds named with no amount | B07/B09 | REPRODUCIBLE | `docs/v1_run.md`; SVG bar 139.5/240 = 43/74. The build asserts 43 + 31 = 74. Drawn as ONE split track, so the frame says "43 of what we had" rather than "43 answered". |
| 23 | **The self-checks flagged 15 of the 47 quarters that ended wrong — most are not caught** | B07 | REPRODUCIBLE — **read this one** | `docs/v1_run.md`; SVG bar 76.6/240 = 15/47. The build asserts flagged < unflagged, because a beat about self-knowledge that let 32 missed cases go unsaid would be flattering the system. |
| 24 | Dell's repaid 5.85% 2025 notes were found in a 2023 424B3, an exchange-offer prospectus, not in the prospectus forms the search originally covered | B07 | REPRODUCIBLE | FRICTIONAL.md; description.txt. |
| 25 | P65: a $2,000 minimum denomination (7) and a deal's total (9) are recorded and no longer asked about | B07 | REPRODUCIBLE | `docs/v1_run.md`; FRICTIONAL.md. |
| 26 | The fresh held-out hand-check agrees 5 of 5 — but four of the five are totals-only, a weaker test than last week's | B08/B09 | AUTHOR-ASSERTED (design) / REPRODUCIBLE (count) | `docs/handcheck.md`; FRICTIONAL.md. Both halves are on the frame; "5 of 5" alone would read as stronger evidence than it is. |
| 27 | The first P59 fix was too broad and moved Microsoft's euro offering, dropping the calibration set to 9 of 10; narrowed, it went back to 10 of 10 | B08 | REPRODUCIBLE | FRICTIONAL.md. |
| 28 | A contract only catches impossible numbers; a total debt that is plausible but wrong passes it | B08 | AUTHOR-ASSERTED | FRICTIONAL.md, "What I understand now". Drawn as the ACCENTED limit on B08, because this is the week that introduced the contract. |
| 29 | Everything here is on development quarters; the test split has not been touched, and week 8 opens it | B08/B09 | AUTHOR-ASSERTED | FRICTIONAL.md; description.txt. |
| 30 | Which filings matter, which table rows are instruments and which passage states a missing value are `qwen3:4b`'s judgments; the hand-check transcriptions and the diagnoses of week 6's three additions are a model's reading. Every number in a ledger or a signal was parsed or computed by code | B08/B09 | AUTHOR-ASSERTED | FRICTIONAL.md; each record says so. The reel never says "I transcribed". |
| 31 | The week's gate is CLEARED by Om Mali after manual review, with P68 open (recorded 2026-12-05) | B00/B08/B09 | AUTHOR-ASSERTED | RUN_LOG 2026-12-05 gate entry; FRICTIONAL.md. Drawn as the largest object on B08. |
| 32 | Week 6's three unexplained additions are now diagnosed: two answer-key defects (Applied Digital; Cipher Mining, P67) and one the agent's (Digital Realty, P66) | B08 | REPRODUCIBLE | FRICTIONAL.md; description.txt. |
| 33 | The test suite stands at 190 offline tests, all passing | B08 | REPRODUCIBLE | FRICTIONAL.md. Carried as the third "next" line rather than as a result, because it measures the code and not the output. |
| 34 | Not computed in v1: debt against capex (95 of 95), the unannounced share (95 of 95) | — | REPRODUCIBLE | description.txt. **Not shown on any frame** — B03 is already dense and these are absences, not results. Say if you want them on. |
| 35 | Nothing was spent | all | REPRODUCIBLE | Kokoro TTS local, Remotion, ffmpeg. `$0.00`, no API key. |

## No conflicts found between your files this week

Week 6 had one (`FRICTIONAL.md` and `description.txt` split the 21 settled questions
differently, FACTCHECK row 22 — **still unanswered**). This week `README.md`,
`FRICTIONAL.md`, `narration_script.md`, `description.txt` and the four SVGs agree on every
figure that appears in more than one of them. The only variation is rounding: TeraWulf's
total debt is `−$111 m` on the figure and in the README, `−$111.16 m` in the description.
The reel prints the precise form.
