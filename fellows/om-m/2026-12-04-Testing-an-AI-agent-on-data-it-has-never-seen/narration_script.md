# Testing an AI agent on data it has never seen — narration script

**AI Debt Tracker, week 8**

**Target:** 2:05–2:20 · 312 spoken words
About 2:05 at 150 words per minute, 2:14 at 140. Steady, unhurried. Let each number land. Where the spoken form differs from what's on screen, it is written out below.

The story of this week: the tracker meets data it has never seen, for the one time that counts, and loses to the simplest
baseline. The reason turns out to be small and specific: it finds the bonds but not the year they are due.

---

### 0:00 — Opening · on camera

> Hi I'm Om Mali. This video is about running my AI debt tracker, exactly as frozen, on the test quarters it has never
> seen, once, and finding out it loses to the simplest baseline. This is week 8 of the AI Debt Tracker.

*Shot: straight to camera.*

---

### 0:15 — The run · cut to `adt-w8-once.png`

> The test split is four hundred company-quarters, held back since week one. Version one ran all four hundred, with zero
> crashes, in about four and a half hours. My laptop ran out of memory twice, so it ran in three sittings, but each
> quarter ran once. That matters, because the test split only counts if you look at it once.

*Shot: the three bars, then "three sessions".*

---

### 0:40 — The result · cut to `adt-w8-results.png`

> Here is the result. Graded bond by bond, version one found seventy-four percent of the bonds. Copying last quarter's
> report forward found ninety-two. A few regular expressions found ninety-six. Paired on the same quarters, the tracker
> is eighteen points below the floor, and the interval doesn't come close to zero. But give it the right starting ledger,
> and the same run finds ninety-six percent. So the problem is how it reads the starting ledger.

*Shot: the red bar, then the line under it.*

---

### 1:10 — Where it loses · cut to `adt-w8-where.png`

> And most of that is one thing. Mastercard: the tracker found all twenty-four bonds, with their coupons and amounts,
> but not one due year. The grader matches bonds on their due year, so every one counts as missed. That alone is four
> hundred and eighty-three of the eight hundred and one bonds it lost.

*Shot: the red bar, then the Mastercard line.*

---

### 1:35 — Where it holds · cut to `adt-w8-groups.png`

> On the twenty-five AI companies it was tuned on, it's close to the baseline, and no difference is shown. On seventy-five
> other companies it falls twenty points behind. And two parts I built turned out to add nothing measurable: the
> investigators and reading the exhibits. Running four companies at once is only eleven percent faster, because the GPU
> has one slot.

*Shot: the two pairs of bars, then the bottom lines.*

---

### 2:05 — What's next · on camera

> Next week: fix the missing years on development data only, then run the test split once more, as version two.

*Shot: end card.*

---

## Notes

**"Four hundred, zero crashes, about four and a half hours"**: 400 of 400 episodes, 276 minutes of wall time over three
sessions (47 + 43 + 185). The system stopped the run twice for low memory; each resume skipped finished episodes and
continued unfinished ones from checkpoints. Before every run a check confirmed the frozen tree (48 files, 0 changed; the
grader amendment from week 7 logged) and the model digest.

**"Seventy-four, ninety-two, ninety-six"**: L1 recall on 329 episodes: v1 73.8%, B0 91.6%, B1 95.7%. Precision is close
for all three (91.0%, 92.6%, 92.7%). B1 here is not last week's document test: it is B0's starting ledger plus the
filings the tracker's own triage kept, read by regex and applied naively.

**"Eighteen points below the floor"**: v1 − B0, paired, −17.8 points (−22.8 to −13.2).

**"The same run finds ninety-six"**: A4, oracle start (B0's opening ledger from the answer key), 95.7%; +21.9 points over
v1 (+17.4 to +26.8). It reuses v1's saved readings, so the only difference is the starting ledger.

**"Twenty-four bonds, not one due year"**: Mastercard's opening ledger, logged as P69 in DESIGN.md. Across all 400
opening ledgers, 1,529 of 4,700 bonds had no year. The grader pairs on the year, so a yearless bond is a miss, not an
extra; that is why precision holds while recall falls.

**"Four hundred and eighty-three of eight hundred and one"**: bonds v1 misses that A4 finds, in the 81 episodes where
half or more of the opening bonds have no year. The rest: bonds read with years but missed 159, no debt table found 78,
no bonds read 43, a different opening report 38.

**"Close to the baseline, no difference shown"**: AI-25, 82.9% vs 89.2%, −6.3 (−18.5 to +5.2). Other companies: 71.6% vs
92.2%, −20.6 (−26.2 to −15.5). "It was tuned on" is my reading: the opening reader's fixes were all made on AI-25 dev
reports.

**"Add nothing measurable"**: investigators +0.1 points (A1, all 400); exhibits +0.4 (A2, AI-25 only). "Eleven percent
faster": A3, 16 episodes, 9.1 vs 8.2 minutes (1.11×).

**Not said aloud.** B2 (one model call per document) ran on the AI-25 only: 93.3%. A5 was not run (v1 already uses
`qwen3:4b` everywhere). The signal contract held for 398 of 400 records; the two refused are new defects P70 and P68.
A2 lost 40 episodes to a 7-second empty reply from SEC (P71); all completed on resume.

**Reviewed and cleared.** I reviewed the week's outputs manually and cleared the gate (recorded 2026-12-05). The v1 git
tag is still not made.

**If you run long,** drop "That matters, because..." at 0:15 and the last sentence at 1:35.

## Where every number comes from

| Line | Number | Source |
|---|---|---|
| 0:15 | 400 of 400, 0 crashes, 276 min, 3 sessions | AI Debt Tracker `docs/test_results.md` |
| 0:40 | 73.8%, 91.6%, 95.7%; −17.8 (−22.8 to −13.2); A4 95.7% | `docs/test_results.md` |
| 1:10 | Mastercard 24 of 24 without a year; 483 of 801 | `DESIGN.md` P69; `docs/test_results.md` |
| 1:35 | 82.9 vs 89.2, −6.3 (−18.5 to +5.2); 71.6 vs 92.2; +0.1; +0.4; 1.11× | `docs/test_results.md` |

## Figures (in this folder)

- `adt-w8-once.png`: the run. 400 of 400 episodes, company records 398 of 400, sector records 12 of 12, 0 crashes, 276 minutes, 3 sessions.
- `adt-w8-results.png`: recall for B1, B0 and v1; the paired difference against B0; precision; A4.
- `adt-w8-where.png`: the 801 bonds by cause, with the 483 without a year in red; Mastercard; 1,529 of 4,700.
- `adt-w8-groups.png`: v1 and B0 on the AI-25 and on the other 75 companies, with intervals; investigators, exhibits, parallelism, the A4 gap.

Each has an `.svg` beside it. Every number is read from the project's generated reports, and the figure build fails
if any differs from the recorded value.
