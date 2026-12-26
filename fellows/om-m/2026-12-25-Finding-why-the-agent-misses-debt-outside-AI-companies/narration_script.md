# Finding why the agent misses debt outside AI companies — narration script

**AI Debt Tracker, week 11**

**Target:** 2:00–2:15 · about 300 spoken words
About 2:00 at 150 words per minute, 2:10 at 140, plus the pauses at each cut. Steady, unhurried. Let each number land.
Where the spoken form differs from what's on screen, it is written out below.

The story of this week: the plan was extended by six weeks. To improve the tracker on companies outside AI, it first
needed practice data for them. With that data, the misses could be sorted by cause, and the main cause turned out to
be fixable.

---

### 0:00 — Opening · on camera

> Hi I'm Om Mali. This video is about finding out why my AI debt tracker misses debt at companies outside the AI
> sector, and choosing what to fix. This is week 11 of the AI Debt Tracker.

*Shot: straight to camera.*

---

### 0:14 — A gap in the practice data · cut to `adt-w11-practice.png`

> Last week ended the original plan, and I extended the project by six weeks. The tracker does well on the twenty-five AI
> companies, but trails a simple baseline on the seventy-five others. Every fix so far was tried on practice data for the
> AI companies only. The other seventy-five appeared only in the final test. So this week I built three hundred practice
> cases for them, from earlier quarters, without touching the test.

*Shot: the top two bars, then the red one.*

---

### 0:44 — The result · cut to `adt-w11-result.png`

> I ran the tracker, unchanged, on all three hundred. No crashes. It found seventy-seven percent of the bonds. Simply
> copying last quarter forward found ninety-four. Both are about ninety-two percent accurate in what they list. So the
> problem is bonds it misses, not bonds it invents.

*Shot: the grey bar, then the red bar, then the gap line.*

---

### 1:06 — Why it misses · cut to `adt-w11-misses.png`

> Most misses are bonds the company already owed: six hundred and twenty-one. Sorting them by cause showed something
> useful. Often the tracker read the right row, then filed it as the wrong kind. Devon's "five and a quarter percent,
> due September 2024" was saved as "other". That is a coding fix, not a model problem. I also found that Hertz's
> car-financing notes are listed as bonds in every quarter, not just the one case we saw before.

*Shot: the top red bar, then the second red bar, then the two lines below.*

---

### 1:38 — The week · cut to `adt-w11-week.png`

> The week also delivered a quarterly note on the AI companies' debt, with every number checked back by code, and a
> sturdier daily job that keeps running when another copy of the model is on the machine.

*Shot: the first four boxes.*

---

### 1:54 — What's next · on camera

> I reviewed the results, cleared the week's check, and chose next week's fixes: keep bond rows as bonds, leave out
> car-financing notes, then work on the remaining misses.

*Shot: end card.*

---

## Notes

**"Extended the project by six weeks"**: weeks 11 to 16, ending 31 January 2027; approved by me on 2026-12-25
(`DESIGN.md` §11.1).

**"Practice data for the AI companies only"**: the dev split (`manifests/dev.csv`) holds 95 episodes, all AI-25. The
75 generalisation companies were in the test split only.

**"Three hundred practice cases, earlier quarters"**: `manifests/gen_dev.csv`, 300 episodes from 75 companies, dev window
September 2024 to June 2025; no test quarter used. Built by `scripts/run_week11.py episodes`.

**"No crashes"**: 300 of 300, 0 crashes, 227.3 minutes (`docs/gen_dev.md`).

**"Seventy-seven, ninety-four"**: 249 episodes graded bond by bond. v2 L1 recall 77.2% (71.9–81.7), B0 93.8%; paired
v2 − B0 −16.6 points (−21.7 to −12.2).

**"About ninety-two percent accurate"**: L1 precision v2 92.3%, B0 92.4%; paired −0.1 (−2.0 to +1.8).

**"Six hundred and twenty-one"**: bonds in the start report that never reach the opening ledger (`docs/gen_dev.md`, the
opening misses). Rows read, none kept as bonds 257; rows read, most kept as 'other' 86.

**"Devon"**: Devon Energy's opening ledger, 2024-09-30 episode: "5.25% due September 15, 2024" kept as kind "other"
with no due year. 240 opening rows that name a coupon or notes and a due year were kept as something other than a bond;
that count is by text pattern, so these are candidates.

**"Hertz, every quarter"**: securitisation series held as bonds in 4 of 4 practice episodes, 3 of them without the
annual-report switch where week 9 found it (P75). Hertz has no bond-by-bond answer key in these quarters, so the effect
on the score cannot be measured here.

**"Quarterly note"**: `docs/notes/2026-Q3.md`, written by `scripts/quarterly_note.py`; its check reads every number back.

**"Sturdier daily job"**: `scripts/live_daily.ps1` starts the project's own Ollama on a second port when the one running
lacks the model; ran clean 21–25 December.

**"Cleared the week's check, chose next week's fixes"**: `manifests/week11_gate.json`, cleared by me on 2026-12-25 after
reviewing `docs/gen_dev.md`.

**Not said aloud.** The first sorting put 579 misses under "nothing read"; that was a bug in the sorting code (it looked
for rows where the saved record does not keep them), fixed before the results were used.

**If you run long,** drop "That is a coding fix, not a model problem." at 1:06.

## Where every number comes from

| Line | Number | Source |
|---|---|---|
| 0:14 | 25, 75, 300 | `manifests/dev.csv`, `manifests/gen_dev.csv` |
| 0:44 | 77.2%, 93.8%, 92% | `docs/gen_dev.md` |
| 1:06 | 621; Devon; Hertz 4 of 4 | `docs/gen_dev.md`; the run's saved ledgers |
| 1:38 | the note, the daily job | `docs/notes/2026-Q3.md`; RUN_LOG 2026-12-25 |
| 1:54 | gate cleared, fixes chosen | `manifests/week11_gate.json` |

## Figures (in this folder)

- `adt-w11-practice.png`: practice cases before the final test: AI companies 95; other companies 0 before, 300 now.
- `adt-w11-result.png`: share of bonds found on the practice set: the agent against copying forward.
- `adt-w11-misses.png`: the 621 opening misses by cause; the wrong-kind causes in red.
- `adt-w11-week.png`: what the week delivered; next week's fixes in red.

Each has an `.svg` beside it. Every number is read from the project's generated reports.
