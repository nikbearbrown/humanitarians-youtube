# Physics Engine — Week NN

## 2026-12-22 to 2026-12-23 — Coulomb pilot into a shared card template, checks inside the solver
*Written 2026-12-25, reconstructed from the Claude conversation, test output and commits.*

**What I worked on**
- Jash's tasks: turn the Coulomb pilot into the template everyone uses, and build the post-solve checks into the solver itself, not just the tests.
- Shared base `pilot/core.py`: one error type, all 7 SI base units, one unit table with aliases, one input reader, unit checking through the equation.
- `pilot/runner.py`: every card goes through the same checks in the same order (applicability, input, equation, solve, output).
- `pilot/registry.py`: allowlist from a card's registry key to trusted code.
- Schema v1.2: every card must have normal, other-units and reject cases, plus `common_mistakes`.
- Rebuilt Coulomb on the template; moved vertical ball off Coulomb's code onto the shared base.

**What I tried, and what I expected**
- I expected the main job to be moving checks from the tests into the solver. Reading `pilot/coulomb.py` showed `_verify()` already ran inside the solver. The real job was making the checks shared, so no card could skip them.
- Wrote tests that pin down the old pilot's behaviour first, so the refactor couldn't change it silently.

**Where it resisted, and what I did next**
- The old pilot only accepted plain fractions as answers. Most E&M cards have e, π or sin in the answer, so the template switched to exact symbolic answers.
- Vertical ball broke during the refactor: it borrowed unit definitions from `coulomb.py`. Moved it onto the shared base.
- My own old tests failed on Windows: `read_text()` with no encoding reads the card file as cp1252 and crashes on "q₁". Fixed by adding `encoding="utf-8"`. The bug existed before the refactor.
- 4 old tests failed after the Coulomb card file changed: they read `examples[0]` and assumed it was the original example. Fixed by restoring the example order. The tests still depend on order, which is a weakness.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote the template, core, registry, schema v1.2, the Coulomb rebuild and the tests. I accepted these after running the tests locally.
- Claude's first plan assumed the checks lived only in the tests. After I uploaded `coulomb.py`, it corrected that.
- Claude diagnosed the Windows encoding error and the example-order failures from my test output. I applied the fixes.
- I asked for exact line-by-line changes instead of full files for existing files (e.g. `vertical_ball.py`). That showed one of Claude's summary claims was wrong: only one of four error messages stayed the same.

**What I understand now, and what I still don't**
- Understand: a check that lives only in tests doesn't protect live answers. Putting the checks in a shared runner means a new card can't skip them.
- Understand: a substitution check reuses the same equation, so it can't catch wrong physics. Independent checks (scaling, cross-card) are needed.
- Still don't know: whether a failed check should raise an error (pilot) or return Needs Review (engine). This is Jash's decision, still open.

**Evidence**
- `python -m unittest discover -s tests -v`: 29 new tests passing at the end of this stage; the old pilot tests also passing.
- Planted errors: with the in-solver checks switched off, a wrong-answer test fails; with them on, it passes.
- Files: `pilot/core.py`, `pilot/runner.py`, `pilot/registry.py`, `schemas/physics-card-v1.2.schema.json`, `docs/how-to-add-a-card.md`.

## 2026-12-23 to 2026-12-25 — E&M cards
*Written 2026-12-25, reconstructed from the Claude conversation and test output. Not written at the time.*

**What I worked on**
- All 9 engine E&M cards, as 12 card files: Coulomb, point-charge field, force on a wire, RC time constant, RC voltage at one τ, orbit radius, orbit period, Faraday coil, Gauss sphere inside, Gauss sphere outside, image charge, series-parallel (5 outputs).
- Each card: a code file, a v1.2 card file (normal, other-units and reject cases, teacher guide) and its own tests.
- Runner features added along the way: `input_checks`, `Transform`, `solve_values` (cross-card checks), `target_name`, multi-output cards.

**What I tried, and what I expected**
- Decisions I made when asked:
  - option A: the card never assumes a missing value; "perpendicular" must arrive as 90°, "a loop" as N = 1
  - split RC and the charged-particle card into two cards each
  - option B for series-parallel: extend the runner for multi-output cards instead of making 5 small cards
- I expected the 9 engine cards to map one-to-one. Splits made it 12 files.

**Where it resisted, and what I did next**
- The engine card for force on a wire takes degrees; the template had to convert degrees to radians exactly. The card file and the code disagreed about the angle's main unit; the consistency test caught it.
- Multi-output support changed the runner that every card depends on. Before the change, a test froze what single-output cards return; it passed before and after.
- A stale Python cache made tests fail after a file was restored. Fix: delete the `__pycache__` folders.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude wrote every card, test and runner change. I ran the tests locally, applied the edits, and committed per card.
- Claude found engine bugs while checking each card against `formula_kb.py`. These are noted for the handoff, not fixed in the engine.
- I chose options A and B and the card splits. I asked for exact changes when summaries were too vague.
- I asked whether every card met Jash's full checklist. The audit showed two of the four checks ("right card picked", "values read correctly") weren't really done at the card level. That led to the text fixtures.

**What I understand now, and what I still don't**
- Understand: the solver only sees typed inputs, so it can't tell whether the right card was picked or a value was read correctly. That needs the problem text.
- Understand: why the split cards take fewer inputs (R and C cancel at t = τ; the period doesn't depend on speed).
- Still don't: physics review hasn't happened. Every card and teacher guide is `draft`, written without a physics teacher.
- Still don't: there's no code that picks "the next hint only". The cards hold the hints, but the tutor logic isn't built.

**Evidence**
- 94 new tests passing after the last card; 20 old team tests also passing.
- Planted mistakes refused by the solver: cos instead of sin, diameter instead of radius, 37% instead of 63%, d instead of 2d, mv² instead of mv, the point-charge formula inside a sphere, adding branches instead of combining them in parallel.
- Engine issues found:
  - EM-002, EM-006 and EM-008 flag negative charges or decreasing fields as Needs Review even when correct
  - two values of k (…786.17 vs …792.3)
  - golden EM-008 never says the field is perpendicular
- Files: `pilot/*.py` (one per card), `cards/examples/*.card.json` (12), `tests/test_*.py`.

## 2026-12-25 — Text fixtures for card choice and value reading
*Written 2026-12-25, partly at the time, partly reconstructed from the conversation.*

**What I worked on**
- `fixtures/text/em-text-fixtures.json`: 33 problem texts across all 12 cards, with the right card(s), values, signs, units, source phrases and assumptions.
- `pilot/score_extractions.py`: a grader that scores card match, extraction, outcome and answer separately, and flags STOP-SHIP for any false Verified.
- `pilot/make_reader_prompt.py`: builds the reader prompt (texts, cards, reviewed constants, no answer key).
- `docs/text-fixtures.md`.

**What I tried, and what I expected**
- I expected to run the grader right away. The file of reader answers didn't exist, and nothing produced it.

**Where it resisted, and what I did next**
- No reader existed. I asked how I was supposed to get results; Claude admitted the gap and built the prompt builder.
- Building the prompt exposed a flaw: a reader would use its own value of k, and correct readings would be graded as wrong. Fixed by adding reviewed constants to the prompt.
- First real run (Claude in a new chat): card match 33/33, extraction 20/24, no STOP-SHIP. All 4 failures were the Coulomb target-name bug in the prompt (`force` vs `force-magnitude`), not reading errors. Fixed, with a test that keeps prompt and solver in agreement.

**What Claude or another person contributed — accepted, changed, rejected**
- Claude designed and wrote the fixtures, grader, prompt builder and tests.
- I questioned the missing step (how to get the reader's answers). That led to the prompt builder and the constants fix.
- I ran the reader and the grader. My first run found the Coulomb target bug.
- Claude proposed an automated reader script; it's on hold until Jash approves an API key.

**What I understand now, and what I still don't**
- Understand: the grader must test against a real reader. A perfect fake reader only proves the grader works.
- Understand: a mismatch between reader and card should make the solver refuse, not answer wrongly. Run 1 showed that happening.
- Still don't: a real reading rate. One run isn't enough, and the prompt tells the reader that "perpendicular" means 90° and "a loop" means one turn, so it measures reading under clear instructions.

**Evidence**
- `python -m unittest discover -s tests -v`: 116 new tests and 20 old, all passing.
- Grader planted-error tests: the lost minus sign (the V004 case), cm read as m, a conductor sent to the insulator card, and a missing unit guessed — all flagged STOP-SHIP.
- Run 1 output: `card_match 33/33, extraction 20/24, outcome 29/33, answer 20/24, no STOP-SHIP`.
- Open: reader runs 2 and 3; physics review; Jash's decisions (how a failed check behaves, whether the engine adopts the checks, the image-charge normal case, an API key).