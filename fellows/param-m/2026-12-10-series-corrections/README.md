# Physics Engine series: corrections, 10 Dec 2026

The 12 videos were built from the engine at
[`jashshah127/humanitariansai@2dc4aa4`](https://github.com/jashshah127/humanitariansai/tree/2dc4aa4/physics-engine)
(19 Oct 2026). Since then the team has merged 108 commits to `physics-engine/`. This page lists
every narration line that no longer matches the engine at
[`d56ca20`](https://github.com/jashshah127/humanitariansai/tree/d56ca20/physics-engine)
(9 Dec 2026), and every line I re-checked that still holds. The videos themselves are not
edited: they describe the engine at the commit they cite, and this page carries the update.

## Lines that are now out of date

| Video | Line as narrated | What is true at `d56ca20` | Evidence |
|---|---|---|---|
| 01 Who Does the Math | "And it isn't deployed." | The engine runs as a web app with sign-in and guest access. The team's test battery ran against the live app on 9 Dec. | `tests/battery/results/2026-12-09-physics.json` (`app`: `physics-engine-hr0x.onrender.com/app`); `render.yaml`; guest access: commit `99b6a53` (18 Nov) |
| 10 Where It Went Wrong | "To be clear, nothing is deployed yet." | Same as above: grade mode is reachable in the live app (`/app?mode=grade`). | E2E suite covers grade mode (commit `a4262c6`, 8 Dec) |
| 12 Measure First | "And nothing is deployed yet." | Same as above. | as above |
| 03 Five Steps, One Answer | "thirty-one of them in this version" | 33 cards. Two were added on 1 Dec: `MECH-CIRC-FRICTION` and `EM-ELEC-IMAGE-PLANE`, both tested against textbook values (Halliday & Resnick; Griffiths eq. 3.12). | `eval/ci_check.py` prints "all 33 cards solve symbolically"; commit `2bbf472` |
| 08 Check It Another Way | "eleven of the thirty-one cards add a third check" / "twenty of the thirty-one cards have no independent path yet" | 13 of 33 cards carry an independent check (`verify_fn`); 20 still do not. | counted from `engine/formula_kb.py` at `d56ca20` |

## Lines I re-checked that still hold

| Video | Line | Status at `d56ca20` |
|---|---|---|
| 01, 12 | No baseline: nobody has measured how a plain chatbot does on the same problems. | Still true. `eval/baseline_eval.py` exists; no results are committed. A frozen dev/test split of UGPhysics problems (87 / 59) was committed on 30 Nov (`eval/split_dev.txt`, `eval/split_test.txt`) so the run can be honest when it happens. |
| 01, 10, 11 | No student has used it. | Unknown, not known false. The app is reachable and logs problems for admins, but I have no data on student use, so I am not claiming either way. |
| 03 | Six cards qualify (cards that solve for `v` or `s`). | Still six: `MECH-KIN-1D`, `MECH-DYN-INCLINE`, `MECH-ENE-SPRING`, `MECH-GRAV-ORBIT`, `WAVE-BASIC-RELATION`, `WAVE-FROM-EQUATION`. |
| 05 | "vibrations and waves had one hundred seventy-nine problems, and zero cards" | Correct as history: it describes the measurement that led to the wave cards. |

## What changed in the engine since the series (for viewers who want the current picture)

- **Live app:** sign-in (Supabase), guest access with server-side limits, Solve / Tutor / Grade
  screens, a Help page and "Was this helpful?" feedback (Atharva Dalvi).
- **Backend and data:** de-identified problem log with PII redaction, auto-tagging, embeddings
  and similar-problem search for admins, admin dashboard, weekly admin digest, 90-day data
  retention, security review and load test (Shailly).
- **Checks on the answer:** a grounded-parse check, so an answer is Verified only when the
  model's numbers are actually written in the problem (Dhruv, `3d9aa7b`); "Needs review" for
  negative inputs, missing units and faster-than-light answers (`cf51a31`).
- **Testing:** a 62-case test battery run by people against the live app, with expected answers
  worked out independently first; first physics run 15/23 on 9 Dec (Atharva, Maitry, Harsh);
  a Playwright end-to-end suite.

Credit: all of the above is the team's work. My part in this folder is checking my own
videos against it.
