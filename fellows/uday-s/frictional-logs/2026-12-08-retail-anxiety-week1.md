# Frictional log — Retail Investor Anxiety Index, week 1

**Date:** 2026-12-08 · **Branch:** `feat/retail-anxiety-index-week1`

## What was tried

Pick an unclaimed recipe and start building it: the frozen sample corpus and step 1.

## Where the work resisted

- **"Unclaimed" needed evidence, and name-matching wasn't enough.** 82 recipes showed no
  commits, scripts, data, log entries or branches. But SEC filings, patents, news sentiment
  and earnings calls have upstream branches or subsystem folders under different names, so
  the topic had to be checked by hand too.
- **The original lives in quarantine.** `data/mycroft-main/` may only be read for a named
  file the user asks for. Asked first; opened only that file.
- **The recipe is someone else's text.** 308 of its lines are from the June import. Built
  every script to the recipe's existing contract (paths, and exactly `--sample` and
  `--no-write`) so the recipe needed no edit. Closing its `[TODO: DEV]` markers will.
- **I nearly invented a value in the harness.** `dropped_by_1A` was a placeholder empty list:
  it would have claimed 1A dropped nothing, in a project whose first rule is not inventing
  counts. Computed it instead; it dropped three.
- **Windows printing again.** An emoji title broke the console (cp1252), and `python -I`
  ignores `PYTHONIOENCODING`. `-X utf8` fixed it.
- **The clean set's index came out at exactly 50.** A coincidence of fixture design (50.08),
  but useful: it is the same number the original invents for an empty subreddit, which makes
  the point better than any example I would have written on purpose. It also means a parity
  check on the headline index alone would pass a port that returned the default.

## What was done

24 clean posts, 15 planted defects with expected detections, the original's own behaviour
recorded by running its code nodes unchanged, step 1, a 30-check self-test, and a mutation
check: 3/3 planted bugs caught by the intended check.

## What was learned

**Record the original's behaviour; don't describe it.** Running the five code nodes turned
every claim in the defect catalogue into a measured fact, including the invented 50.

**A test that passes first time owes you a mutation run.** 30/30 meant nothing until three
planted bugs each turned exactly one check red.
