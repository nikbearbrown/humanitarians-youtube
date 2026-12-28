# Friction log — Sprint 16

**Project:** Mycroft — Adaptive Model Routing & Inference Gateway
**Project manager:** Durga Sai Tanmay Sangam
**Sprint:** 16 of 16
**Commit:** [`512fe69`](https://github.com/nikbearbrown/mycroft/commit/512fe69a39a58f448b92794931a76d54b586894f) — *Gateway Sprint 16: the ceiling was set from censored data*
**Pull request:** [#98](https://github.com/nikbearbrown/mycroft/pull/98), merged 14 December 2026
**Report:** [REPORT.md](REPORT.md) · **Slides:** [slides.html](slides.html)
**Drive:** [weekly progress folder](https://drive.google.com/drive/folders/15gKaj_nCWFJynkUCNc8EGvfSx_t9daQX?usp=sharing) · [STEM topic folder](https://drive.google.com/drive/folders/1taFWUDfjol1z2_zRAc9nvzEqWsDLV7rF?usp=sharing)
**STEM topic:** [REPORT.md](../12112026paged-experts/REPORT.md) · [FRICTIONAL.md](../12112026paged-experts/FRICTIONAL.md)

---

## 1. I had set the ceiling from numbers the old ceiling produced

Sprint 13's budget note reads well: *"Budget set from measurement, not judgment."* It was set from 464, 803 and 963 output tokens. Two of those three were calls that had been **cut off at 512**. They are not measurements of how long an answer is; they are measurements of where the old ceiling was.

Writing "from measurement, not judgment" over the top of that made it harder to question, not easier. The sentence was true about the process and false about what the process could know.

**Status.** Fixed in policy 0.5.0, and the rule is now in the file rather than in my head: a ceiling is set only from a run in which no call reached it. `realtraffic.py` enforces it by refusing to name a winner when any call sat at the budget.

**What I would carry forward.** "Measured, not guessed" is not a defence. The question is what the measurement was able to see.

## 2. The correction I shipped in Sprint 14 was one of four, and I did not say so

Sprint 14 reported the comparison with truncated calls removed, and reported one way of removing them: out of the pass rate, left in the cost means. That is defensible. So are three others, and two of those three reverse the answer.

I did not notice at the time because I did the arithmetic by hand, once, in the direction I had already framed. Writing the tool is what surfaced it — four corrections, computed the same way every time, printed side by side whether or not they agree.

**Cost of the omission.** Section 18 states a break-even outcome as though the data produced it. The data produced four, depending on a choice the report does not mention making.

## 3. The budget was the smaller problem, and I nearly stopped before finding the bigger one

The sprint's stated goal was a corrected budget. That was achieved by the second command. Everything after it — comparing the same requests across the two dates — was not in the plan, and is where the real finding is: 8 of 16 comparable calls changed outcome on identical prompts.

Had I stopped at "budget fixed, mid wins, recommendation restored", the report would have been clean, wrong, and a tier recommendation would have gone out backed by a measurement that moves more than the gap it measures.

**Why I kept going.** The new pass rates were *close* to the old ones — 40→45, 64→70 — and that similarity looked like corroboration. Checking per request rather than per tier is what showed it was not.

## 4. A result file could only tell you its budget if it had hit it

`realtraffic.py` initially had to infer the budget in force from whichever rows were recorded as truncated. That is the same defect one level up: the only run you could read the ceiling off was a run the ceiling had censored, and an uncensored run — the one you actually want — was unreadable.

**Fixed.** `handoff.py` now records the effective budget on every measured row and in the result header, and the tool prefers the recorded value. Two tests cover it, including a run that spans two budgets and therefore has no single ceiling.

## 5. I committed a file with conflict markers in it

The `git add` list I was working from included `logs/RUN_LOG.md`, which was still mid-merge and unresolved. Git stages a conflicted file without complaint if you name it explicitly, so the sprint commit became a merge commit carrying raw `<<<<<<<` markers in the run log.

Caught by checking `git show HEAD:logs/RUN_LOG.md` before pushing rather than after. Fixed by amending, since nothing had been pushed.

**Root cause.** A command sequence assumed an earlier step had run. It had not, and nothing in the sequence checked.

**What changed.** The resolve step now prints a count of remaining markers, and that count gets looked at before the commit rather than after the push.

## 6. The API key was not rotated before a billed run

The project's `GROQ_API_KEY` has been flagged for rotation since 10 September 2026. It has since been pasted in cleartext into working sessions repeatedly and now appears in several screenshots. These 21 calls were billed to it.

Logged plainly because the run log is the record and this belongs in it. Still open.

---

## Open at the close of the plan

| Item | Since |
|---|---|
| Rotate the Groq API key | 10 Sep 2026 |
| Repeats to settle cheap vs. mid — 66 calls, about $0.028 | 14 Dec 2026 |
| Fixtures for `contradiction_report` | 29 Nov 2026 |
| The two disputed benchmark fixtures (`contra-003`, `extract-004`) | 10 Sep 2026 |
| Sprint 5 and Sprint 7 run-log backfill | Sep / Oct 2026 |
| `FINDINGS.md` carries section 16 twice, with conflicting prices | found 14 Dec 2026 |

The duplicated section 16 is worth a note: the two copies price `openai/gpt-oss-20b` output at $0.60 and $0.30 per 1M respectively. `prices.json` version 2026-11-17 says $0.30, so the first copy is wrong. Left in place rather than deleted, per the repository's archive-don't-delete rule, for a human to rule on.
