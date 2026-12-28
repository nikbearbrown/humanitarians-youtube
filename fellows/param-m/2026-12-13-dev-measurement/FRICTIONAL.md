# FRICTIONAL - First engine measurement on the UGPhysics DEV split

**Written 2026-12-13.** Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Run the engine end to end (model parse → cards → SymPy → badge) on the 83 frozen DEV
  problems, and run the same model on the same problems with no engine, scored by the
  same harness. Expected: the engine answers few problems but is rarely wrong when it says
  Verified; the plain model answers most problems and is wrong more often.

## Where it resisted, and what was done next

- **Free quota.** The first model, gemini-3.6-flash, allows 20 free calls a day. The run
  stopped after 29 problems. Switching models mid-run would mix two parsers, so the run
  restarted from zero on one model.
- **Gemma 4 returned its reasoning first.** Reading the reply's first part handed the
  model's thinking to the JSON reader, so every parse failed. The engine now skips parts
  marked as thoughts (CI: `model reply skips thought parts`).
- **Retries inside the same minute.** A per-minute 429 was retried after 1, 2 and 4
  seconds, so parallel runs aborted. Retries now wait as long as Google says, and stop at
  once on a per-day limit (CI: `model retries follow the quota`).
- **Gemma's free servers were overloaded** (several minutes per call, then timeouts). The
  final run uses gemini-3.1-flash-lite for both sides, so the comparison is like for like.
- **A confidently wrong answer.** In the 29-problem run, a two-ball problem was parsed with
  only one ball's numbers; the projectile card answered 8.49 m (truth 2.8 m) and badged it
  Verified. The engine now flags a value with a unit that the problem gives but the parse
  never used (CI: `parse used every given quantity`); replaying the saved parses, that
  answer moves to Needs review and no correct Verified answer is lost.
- **The scorer was wrong about some correct answers.** 4.0e-11 F scored wrong against
  "40 pF/m", 3.95e-5 H against "39.5 µH", because those units were compared as-is. Added
  to the unit table (CI: `benchmark reads DEV units`). This affects both sides.

- **Real parses missed cards that hand parses reached.** The model wrote `Re` for the
  Moon's radius, `Q` for a shell's charge, `I_total` for a current. Three narrow rename
  rules fix those (CM-1566, CE-38, CE-246 now Verified and right); five other misses are
  the model misreading the problem and were left as findings, not patched.

## What Claude contributed, and what Param decided

- Claude: ran the measurement, wrote the plain-model baseline script, found and fixed the
  four problems above, regraded from saved replies, wrote this note.
- Param: supplied the free model key, asked for the work to continue, and reviews it.

## What is understood, and what is still open

- The DEV split was used for this run. The TEST split stays closed until the engine
  is frozen for a one-time checkpoint.
- One model, one run, temperature 0. Another parser model would give different numbers.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._
