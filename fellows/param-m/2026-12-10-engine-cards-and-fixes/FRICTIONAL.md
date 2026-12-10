# FRICTIONAL - Physics Engine: 7 formula cards, a solver fix, symbolic scoring

**Written 2026-12-10.** Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Target the battery's "no card" misses first, because each fix is checkable against a worked
  answer that existed before the card did. Expected six cards; seven landed (an extra card for
  three unequal parallel capacitors).

## Where it resisted, and what was done next

- A first incline-up card hung for minutes at 13°. Tracing it showed the existing slide-down and
  projectile cards had the same stall at 13° and 37° and returned no answer. Fixed once, in a
  shared helper, with a CI line so it can't come back.
- OpenStax has no printed sliding-*up* example; the test uses Example 6.14 with the friction
  sign flipped and says so in the code comment.
- OpenStax Example 8.8 prints 130 µJ for what computes to 128 µJ; it was left out as a test.
- A new subtopic label "Capacitors" failed the check that classifier labels match the database
  seed; the cards use the existing "Circuits" label instead of touching a migration.
- The symbolic scorer "worked" on first run but scored some correct answers wrong without any
  error; each misread got its own test case.
- The grounding check (built by the team for safety) will likely still badge P017 and P018
  "Needs review". Left as a finding rather than loosening a safety check.

## What Claude contributed, and what Param decided

- Claude: planned the work, ran three parallel coding agents (E&M cards, mechanics/wave cards,
  symbolic scoring) in separate branches, independently re-checked each card with new numbers,
  merged them, found and fixed the odd-angle stall, restored the README.
- Param: set the goal (coding-heavy, impactful work), asked for parallel agents, and reviews
  before anything is pushed or a PR is opened.

## What is understood, and what is still open

- 40 cards, all symbolic; 20 with an independent check.
- Live results depend on the parser using the new names: the next battery run will tell.
- The baseline and the UGPhysics run are the next steps; both need a model key.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._

---

**Later on 2026-12-10.**

- The second round went past the battery: three more agents (grounding words, DEV gap analysis,
  second DEV batch) in separate branches, each re-checked with new numbers and a scan that no
  UGPhysics problem text entered the repo, then merged.
- I first told Param the −4 kg bug had been fixed by the team's negative-input rule. Reading
  Harsh's notes showed it still failed on the live build that contained that rule, because the
  minus was lost earlier, in parsing. Corrected, and fixed in grounding instead.
- The DEV split was given to the agents as a file holding only DEV problems, and the full
  download was deleted, so the TEST split could not be opened by accident.
- Changing the user-facing message touched `physics_mode.py` and `server.py`; one existing test
  expected the old generic wording and was updated to the new one. Caught before anything left
  the laptop.
- Card count 33 → 54; DEV hand-parse 9 → 28 of 83. The second number is easy to over-read, so
  every place it appears says it is not an accuracy number.

---

**Third round, 2026-12-10.**

- Re-checking a capacitor card by hand showed the final "Verified" check used a fixed
  threshold. For answers near 10⁻¹² a 50%-wrong value slipped through. That was the most
  important find of the day, and it was in the shared pipeline, not in a new card.
- Replaying the battery offline turned up a regression already on `main`: "5 A" counted as
  unitless. It was found because the replay was built, not because anyone was looking for it.
- The naming agent declined one of the five rename cases it was given (P017 `t1`), because
  guessing could produce a confident wrong answer. That refusal was kept.
- Two agents changed the same glossary and CI files; the merges were resolved by keeping both
  sides, and the full suite was rerun after each merge (56 checks, demo 16/16, phase-1 5/5).
