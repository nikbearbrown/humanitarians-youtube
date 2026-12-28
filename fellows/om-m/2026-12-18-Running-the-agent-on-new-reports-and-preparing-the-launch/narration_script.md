# Running the agent on new reports and preparing the launch — narration script

**AI Debt Tracker, week 10**

**Target:** 2:00–2:15 · 291 spoken words
About 1:56 at 150 words per minute, 2:05 at 140, plus the pauses at each cut. Steady, unhurried. Let each number land. Where the spoken form differs
from what's on screen, it is written out below.

The story of this week: the last week of the plan. The tracker now runs by itself on new reports and grades itself
when the real answer arrives. On reports nobody had seen, it tells the same story as the test: good on the AI
companies, behind on the rest.

---

### 0:00 — Opening · on camera

> Hi I'm Om Mali. This video is about running my AI debt tracker on brand-new company reports, and getting it ready for
> others to use. This is week 10 of the AI Debt Tracker.

*Shot: straight to camera.*

---

### 0:13 — How it runs now · cut to `adt-w10-live.png`

> Until now, every test used old reports. This week the tracker runs every morning on its own. It checks for new filings
> from the twenty-five AI companies, reads only what is new, updates each company's debt record, and grades itself when the
> company's official report arrives. The code is frozen, exactly as tested last week.

*Shot: the four boxes, then the red one.*

---

### 0:38 — Reports nobody had seen · cut to `adt-w10-replay.png`

> To get a result now, I replayed the latest quarter: reports filed this autumn, that nobody looked at while building it.
> Across ninety-one companies it found eighty-one percent of the bonds. Copying last quarter forward found ninety-six. On
> the AI companies alone it found ninety-nine percent, ahead of copying forward, and it caught every new bond. It is the
> same picture as the test, one quarter later.

*Shot: the top three bars, then the bottom three.*

---

### 1:10 — One worked example · cut to `adt-w10-amd.png`

> Here is one company: AMD. In August it sold four new bonds. Copying forward misses all four. The tracker found them,
> because the AI pointed at the words in the filing, and code read the numbers. It is not perfect: its total debt is about
> thirteen percent too high.

*Shot: the red squares, then the grey ones, then the last line.*

---

### 1:34 — Ready to launch · cut to `adt-w10-launch.png`

> I also froze the format other agents read, wrote the launch documents, and made a demo that anyone can re-run from a
> fresh copy. I ran it from an empty folder myself, and got the same result in two minutes. The gap is written down too:
> on companies outside AI, it is still sixteen points behind.

*Shot: the four boxes, then the red one.*

---

### 2:02 — What's next · on camera

> I reviewed the results and cleared the final week's check. The first truly in-advance grades arrive with the year-end
> reports in February. Until then, the tracker keeps running every morning.

*Shot: end card.*

---

## Notes

**"Runs every morning"**: `scripts/live.py daily`, scheduled with Windows Task Scheduler at 9:00 (`scripts/live_daily.ps1`):
new SEC notes data, then v2 on every AI-25 company with new filings, then grading. A company with no new filing is
carried over. The first daily run (18 December 2026) covered all 25 companies with 0 crashes in 19 minutes.

**"Frozen, exactly as tested"**: `live.py` refuses to run if any of the 53 files in `manifests/v2_freeze.json` or the model
digest has changed.

**"Replayed the latest quarter"**: the Q3 2026 reports of 99 companies, each run with the cut-off at the moment its report
was accepted (`docs/live.md`). 91 are graded; 8 filed in December wait for the December notes data. It is a replay of
reports that already existed: unseen, but not run before they appeared. I recorded that when I cleared the gate.

**"Eighty-one, ninety-six"**: L1 recall v2 81.4% (72.4–88.9), B0 (carry forward) 95.7%; paired v2 − B0 −13.1 points
(−21.8 to −5.6). The regex baseline (B1) found 98.9%.

**"Ninety-nine percent, ahead of copying forward, every new bond"**: AI-25, v2 99.0%, B0 89.7%; v2 − B0 +9.3 points (+0.0
to +20.3), on only 9 episodes graded bond by bond. New bonds caught 10 of 10 (B0 0). "Ahead" is fair but the interval
touches zero.

**"AMD, four new bonds"**: `docs/demo.md`: AMD's report holds 8 bonds; v2 matched 8 and B0 4. The four new notes (4.600%
2029, 5.000% 2031, 5.250% 2033, 5.500% 2036) all came from one filing, AMD's term sheet of 13 August 2026 (FWP `0001193125-26-349669`). The ledger also held one
bond the report does not (1 extra).

**"About thirteen percent too high"**: ledger $7.976 bn against the report's $7.079 bn (+12.7%).

**"Froze the format"**: signal contract 1.0, `contracts/signals_1.0.schema.json`, the week 7 draft's rules with only the
version changed. My decision, 2026-12-18. Every live record passes it.

**"Re-run from a fresh copy, two minutes"**: `scripts/demo.py --fresh` with an empty data folder: 121 s, transcript
identical to `docs/demo.md`.

**"Sixteen points behind"**: generalisation set in the replay, v2 − B0 −16.0 points (−25.1 to −8.0); on the test split
−16.3.

**"Cleared the final week's check"**: `manifests/week10_gate.json`, cleared by me on 2026-12-18 after reviewing
`docs/live.md`, `docs/findings.md` and `docs/demo.md`.

**"Year-end reports in February"**: the daily ledgers predict the quarter ending 31 December 2026 (two companies: March
2027); the reports arrive February to April 2027.

**Not said aloud.** The launch documents are `proposal.md`, `system_architecture.md`, `data_architecture.md`,
`docs/findings.md` and `docs/demo.md`. The plan's fifth MCP server (the grader) was built as a package instead, and the
quarterly written note was not done; both are recorded.

**If you run long,** drop "I ran it from an empty folder myself, and got the same result in two minutes." at 1:34.

## Where every number comes from

| Line | Number | Source |
|---|---|---|
| 0:13 | 25 companies | `universe_v1.json`; `docs/live.md` |
| 0:38 | 91; 81.4%, 95.7%; 99.0%; 10 of 10 | `docs/live.md` |
| 1:10 | 4 new bonds; 8 vs 4; $7.98 bn vs $7.08 bn | `docs/demo.md` |
| 1:34 | 121 s; −16.0 | RUN_LOG 2026-12-18; `docs/live.md` |
| 2:02 | gate cleared | `manifests/week10_gate.json` |

## Figures (in this folder)

- `adt-w10-live.png`: how the tracker runs each day; grading when the report arrives in red.
- `adt-w10-replay.png`: Q3 2026 replay, bonds found: all 91 companies and the AI-25, v2 against B0 and B1.
- `adt-w10-amd.png`: AMD's 8 bonds: v2 found all 8, copy-forward 4; the cited words and the numbers code read.
- `adt-w10-launch.png`: what the week delivered; the gap outside AI in red.

Each has an `.svg` beside it. Every number is read from the project's generated reports.
