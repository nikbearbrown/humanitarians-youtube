# FRICTIONAL - One-time TEST checkpoint

**Written 2026-12-13.** Append new entries below; do not rewrite earlier ones.

## What was tried and expected

- Freeze the engine, run it once on the 55 TEST problems, and run the plain model on the same
  problems. Expected lower coverage than DEV, and hoped Verified would stay clean.

## Where it resisted, and what was done next

- Verified did not stay clean: 2 of 5 were wrong on unseen problems. The result is reported
  as measured. No fix was made before writing this up, and none will be scored on TEST.
- The TEST rows were downloaded only for this run, kept apart from the DEV files, and
  deleted afterwards. Problem text is not committed.

## What Claude contributed, and what Param decided

- Claude: froze and tagged the engine, ran both sides, read the three misses, wrote this.
- Param: approved running the one-time checkpoint and reviews the result.

## What is understood, and what is still open

- DEV numbers flattered the engine because the cards and naming rules were built on DEV.
- Next safety rules to build and test on DEV and the battery: a parsed known the card did
  not use; a question word that does not match the asked quantity; bare ratios as givens.

## Your own notes

_Add what you remember: what surprised you, what you rejected, what you would do differently._

---

**Later on 2026-12-13.**

- Built the three rules named above, tested on DEV and the battery only:
  - a parsed value the card doesn't use;
  - a question asking for a different kind of quantity than the one solved;
  - stated ratios treated as given values.
  Each catches its failure shape on synthetic problems. None moves a correct DEV answer
  out of Verified, and none fires on the 23 battery parses.
- I wanted to replay the saved TEST parses through the new rules, as an after-the-fact
  check. It was blocked, and I let that stand: TEST keeps the one score it gave, and the
  rules still need a new held-out set to show they work on unseen problems.
