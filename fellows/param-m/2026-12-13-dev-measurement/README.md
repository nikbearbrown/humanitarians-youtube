# Physics Engine: first measurement against a plain model

**Date:** 13 Dec 2026 · **Repo:** [`jashshah127/humanitariansai`](https://github.com/jashshah127/humanitariansai), `physics-engine/` ·
**Pull request:** [jashshah127/humanitariansai#26](https://github.com/jashshah127/humanitariansai/pull/26) ·
**Full results:** [`eval/dev_results_2026-12-13.md`](https://github.com/parammadan/humanitariansai/blob/param-engine-cards/physics-engine/eval/dev_results_2026-12-13.md)

## Why

Video 12 ("Measure First") ended on an open item: the engine had never been run against a
plain model on the same problems. This is that run, on the 83 frozen UGPhysics DEV
problems. The TEST split stays closed.

## Result

Same model (`gemini-3.1-flash-lite`, free tier) on both sides, same scorer.

| | Engine | Plain model |
|---|---|---|
| Answered | 28 of 83 (17 Verified + 11 Needs review) | 83 (70 gradable) |
| Right, by the dataset's key | 16 of 17 Verified | 53 of 70 (76%) |
| Wrong and shown as trustworthy | 1 (CE-21, where the key itself is 10× off its own formula) | 17, with no warning |
| Wrong answers caught and badged Needs review | 3 of 3 | — |

- The engine answers far fewer problems. Where it answers and says Verified, it was right
  every time once the dataset's own error is set aside.
- The plain model answers everything and is right about three times in four, but nothing
  tells you which quarter is wrong.
- On the 17 problems the engine Verified, the plain model was also right 15 times. The
  engine's value here is knowing which answers to trust, not more right answers.

## What changed in the engine to get here

- A new safety rule: if the problem gives a value with a unit that the parse never used,
  the answer is Needs review. It caught two of the three wrong answers (a second ball's
  speed, a coil's 10 cm left out).
- Model replies from thinking models are read correctly (their reasoning part was being
  read as the answer).
- Retries wait as long as Google asks; a per-day limit stops the run cleanly.
- The scorer converts pF/m, µH, kΩ and similar units (correct answers had been scored wrong).
- Three rename rules let real parses reach their cards; the prompt now asks for the
  engine's name for the asked quantity (`t_stop`, not `t1`).
- CI: 41 checks on `main` → 62, all passing.

## Not yet known

- One model, one run. A stronger parser would change both columns.
- 13 plain answers could not be graded (symbolic or unit-attached answers).
- The DEV numbers after the naming fixes are development numbers, not held-out ones. The
  one-time TEST checkpoint comes after the engine is frozen.

Credit: the engine, battery and DEV/TEST split build on the team's work (Jash Shah, Atharva
Dalvi, Shailly, Maitry Dave, Harsh Gujarati, Dhruv).
